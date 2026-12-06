[CmdletBinding()]
param(
    [ValidateSet('sm86','sm120')][string]$Architecture='sm120',
    [Parameter(Mandatory)][string]$OutputDirectory,
    [Parameter(Mandatory)][string]$PinnedSourceDirectory,
    [Parameter(Mandatory)][ValidatePattern('^[a-fA-F0-9]{64}$')][string]$ManifestSha256,
    [string]$Nvcc='nvcc.exe'
)
Set-StrictMode -Version Latest
$ErrorActionPreference='Stop'
$Root=$PSScriptRoot
$Src=[IO.Path]::GetFullPath($PinnedSourceDirectory)
$null = & (Join-Path $Root 'Install-SidecarSource.ps1') -Action Check -Package $Src -ManifestSha256 $ManifestSha256
if (-not (Get-Command cl.exe -ErrorAction SilentlyContinue)) {
    throw 'Start an x64 Visual Studio 2022 Developer PowerShell with the MSVC C++ workload.'
}
$Compiler=(Get-Command $Nvcc).Source
$Cc=if ($Architecture -eq 'sm120') { 120 } else { 86 }
$Targets=& $Compiler --list-gpu-code
if ($LASTEXITCODE -ne 0 -or $Targets -notcontains "sm_$Cc") {
    throw "Use a CUDA Toolkit with native sm_$Cc support. For SM120 use CUDA 12.8.1 or a compatible later release."
}
if ((Get-FileHash -Algorithm SHA256 (Join-Path $Src 'leaf_vectors.bin')).Hash.ToLowerInvariant() -ne
    '5ced0c85a23f370445c5c13ceb404ceb19f77eed65afa0812e7d244874b3bb52') {
    throw 'Pinned CPU leaf fixture mismatch.'
}
$Out=[IO.Path]::GetFullPath($OutputDirectory)
if (Test-Path $Out) { throw 'Use a new output directory.' }
New-Item -ItemType Directory -Path $Out | Out-Null
$Flags=@('-O3','-std=c++17',"-DSIDECAR_SM=$Cc",'-Xptxas=-v')
function Build-Cuda([string]$Code,[string]$SourceFile,[string]$Output,[switch]$Shared) {
    $CommandArgs=@($Flags)+@("-arch=$Code")
    if ($Shared) { $CommandArgs+='-shared' }
    $CommandArgs+=@((Join-Path $Src $SourceFile),'-o',(Join-Path $Out $Output))
    $Previous=$ErrorActionPreference
    try {
        $ErrorActionPreference='Continue'
        & $Compiler @CommandArgs 2>&1 | ForEach-Object { "$_" } | Tee-Object -FilePath (Join-Path $Out "$Output.build.log")
        if ($LASTEXITCODE -ne 0) { throw "nvcc failed for $Output" }
    } finally { $ErrorActionPreference=$Previous }
}
& $Compiler --version | Set-Content -Encoding utf8 (Join-Path $Out 'NVCC.txt')
Build-Cuda "sm_$Cc" 'streaming_leaf_test.cu' 'streaming-leaf-test.exe'
Build-Cuda "sm_$Cc" 'gather_device_test.cu' 'gather-test.exe'
Build-Cuda "sm_$Cc" 'leaf_bridge.cu' 'sidecar-prover-leaves.dll' -Shared
if ($Architecture -eq 'sm120') {
    Build-Cuda 'sm_120a' 'fp8_tensor_probe.cu' 'fp8-tensor-sm120a.exe'
}
Copy-Item (Join-Path $Src 'leaf_vectors.bin') $Out
$Hashes=[ordered]@{}
Get-ChildItem $Out -File | Where-Object { $_.Extension -in @('.exe','.dll','.bin') } | ForEach-Object {
    $Hashes[$_.Name]=(Get-FileHash -Algorithm SHA256 $_.FullName).Hash.ToLowerInvariant()
}
[ordered]@{ architecture=$Architecture; files_sha256=$Hashes } |
    ConvertTo-Json -Depth 4 | Set-Content -Encoding utf8 (Join-Path $Out 'BUILD.json')
