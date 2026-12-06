param([Parameter(Mandatory)][string]$Installer)
$ErrorActionPreference='Stop'
$ProgressPreference='SilentlyContinue'
$base=Join-Path $env:LOCALAPPDATA ('Sidecar-Fixture-'+[guid]::NewGuid())
$root=Join-Path $base 'managed'
$null=New-Item -ItemType Directory -Path $base
function Package([string]$Version) {
    $pkg=Join-Path $base $Version
    $null=New-Item -ItemType Directory -Path $pkg
    $file=Join-Path $pkg 'demo.txt'
    Set-Content -LiteralPath $file -Value $Version -Encoding ASCII
    $m=Join-Path $pkg 'manifest.json'
    @{schema='sidecar.windows.source.v1';version=$Version;files=@(@{path='demo.txt';sha256=(Get-FileHash -LiteralPath $file).Hash})} |
        ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $m -Encoding ASCII
    return @{path=$pkg;hash=(Get-FileHash -LiteralPath $m).Hash}
}
function Require($Condition,[string]$Label) {
    if (-not $Condition) { throw "Fixture failed: $Label" }
}
try {
    $a=Package 'fixture1'; $b=Package 'fixture2'
    $r=& $Installer -Action Check -Package $a.path -ManifestSha256 $a.hash | ConvertFrom-Json
    Require ($r.version -eq 'fixture1' -and -not $r.mining_started) 'check'
    $r=& $Installer -Action Install -Package $a.path -ManifestSha256 $a.hash -Root $root | ConvertFrom-Json
    Require ($r.active.id -like 'fixture1-*') 'install'
    $r=& $Installer -Action Install -Package $b.path -ManifestSha256 $b.hash -Root $root | ConvertFrom-Json
    Require ($r.active.id -like 'fixture2-*') 'update'
    $r=& $Installer -Action Rollback -Root $root | ConvertFrom-Json
    Require ($r.active.id -like 'fixture1-*') 'rollback'
    Add-Content -LiteralPath (Join-Path $b.path 'demo.txt') -Value 'tampered'
    $refused=$false
    try { $null=& $Installer -Action Install -Package $b.path -ManifestSha256 $b.hash -Root $root }
    catch { $refused=$_.Exception.Message -like '*changed package file*' }
    Require $refused 'tampered source refused'
    $r=& $Installer -Action Status -Root $root | ConvertFrom-Json
    Require ($r.active.id -like 'fixture1-*') 'previous preserved'
    $sentinel=Join-Path $root 'settings.txt'
    Set-Content -LiteralPath $sentinel -Value 'preserve'
    $r=& $Installer -Action Uninstall -Root $root -ConfirmUninstall | ConvertFrom-Json
    Require ($null -eq $r.active -and (Test-Path -LiteralPath $sentinel)) 'uninstall preserves config'
    @{result='PASS';checks=7;native_powershell=$PSVersionTable.PSVersion.ToString();fixture_only=$true} | ConvertTo-Json -Compress
} finally { Remove-Item -LiteralPath $base -Recurse -Force }
