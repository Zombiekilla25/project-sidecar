$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
function Find-App([string]$Name, [string[]]$Candidates=@()) {
    $cmd = Get-Command $Name -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($cmd) { return $cmd.Source }
    foreach ($path in $Candidates) { if ($path -and (Test-Path -LiteralPath $path -PathType Leaf)) { return $path } }
}
function Read-Tool($Path, [string[]]$Arguments=@('--version')) {
    if (-not $Path) { return @{ present=$false } }
    $out = @(& $Path @Arguments 2>$null)
    return @{ present=$true; exit=$LASTEXITCODE; output=($out -join ' ') }
}
$vswhere = Join-Path ${env:ProgramFiles(x86)} 'Microsoft Visual Studio\Installer\vswhere.exe'
$vs = if (Test-Path -LiteralPath $vswhere) {
    & $vswhere -latest -products '*' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath | Select-Object -First 1
}
$vcvars = if ($vs) { Join-Path $vs 'VC\Auxiliary\Build\vcvars64.bat' }
$nvcc = Find-App 'nvcc.exe' @(if ($env:CUDA_PATH) { Join-Path $env:CUDA_PATH 'bin\nvcc.exe' })
$smi = Find-App 'nvidia-smi.exe' @("$env:SystemRoot\System32\nvidia-smi.exe")
$rust = Find-App 'rustc.exe' @("$HOME\.cargo\bin\rustc.exe")
$py = Find-App 'py.exe' @("$env:SystemRoot\py.exe")
$gpu = if ($smi) { @(& $smi '--query-gpu=name,compute_cap,driver_version,memory.total' '--format=csv,noheader,nounits') }
$os = Get-ItemProperty -LiteralPath 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion'
$cpu = Get-ItemProperty -LiteralPath 'HKLM:\HARDWARE\DESCRIPTION\System\CentralProcessor\0'
[ordered]@{
    utc=[DateTime]::UtcNow.ToString('o'); os=$os.ProductName; build=$os.CurrentBuild; architecture=$env:PROCESSOR_ARCHITECTURE
    powershell=$PSVersionTable.PSVersion.ToString(); cpu=$cpu.ProcessorNameString; logical_processors=[Environment]::ProcessorCount
    gpu=$gpu; nvcc=(Read-Tool $nvcc); cuda_codes=(Read-Tool $nvcc @('--list-gpu-code'))
    msvc_on_path=[bool](Find-App 'cl.exe'); vcvars64=[bool]($vcvars -and (Test-Path -LiteralPath $vcvars))
    rust=(Read-Tool $rust @('-vV')); cargo=(Read-Tool (Find-App 'cargo.exe' @("$HOME\.cargo\bin\cargo.exe")))
    python312=(Read-Tool $py @('-3.12','--version')); git=(Read-Tool (Find-App 'git.exe'))
    allocation_authorized=$false
} | ConvertTo-Json -Depth 4 -Compress
