[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidateSet('Check','Install','Status','Rollback','Uninstall')][string]$Action,
    [string]$Package,
    [ValidatePattern('^[a-fA-F0-9]{64}$')][string]$ManifestSha256,
    [string]$Root = (Join-Path $env:LOCALAPPDATA 'ProjectSidecar\WindowsSource'),
    [switch]$ConfirmUninstall
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$Utf8 = New-Object System.Text.UTF8Encoding($false)
$Schema = 'sidecar.windows.source.v1'
function Assert-PlainItem([string]$Path, [bool]$Directory) {
    $item = Get-Item -LiteralPath $Path -Force
    if ($item.PSIsContainer -ne $Directory -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        throw 'Expected a plain file or directory (no reparse points).'
    }
    return $item
}
function Assert-PlainAncestors([string]$Path) {
    for ($dir = [IO.DirectoryInfo][IO.Path]::GetFullPath($Path); $dir; $dir = $dir.Parent) {
        if ($dir.Exists) { $null = Assert-PlainItem $dir.FullName $true }
    }
}
function Read-Package([string]$Path, [string]$Hash) {
    if (-not $Hash) { throw 'Supply a trusted manifest SHA-256.' }
    Assert-PlainAncestors $Path
    $dir = Assert-PlainItem $Path $true
    $manifest = Assert-PlainItem (Join-Path $dir.FullName 'manifest.json') $false
    if ((Get-FileHash -LiteralPath $manifest.FullName -Algorithm SHA256).Hash -ne $Hash) { throw 'Manifest hash mismatch.' }
    $m = Get-Content -LiteralPath $manifest.FullName -Raw | ConvertFrom-Json
    if ($m.schema -ne $Schema -or $m.version -notmatch '^[a-zA-Z0-9][a-zA-Z0-9.-]{0,63}$' -or
        $m.version.EndsWith('.') -or $m.version -match '^(?i:con|aux|nul|prn|com[1-9]|lpt[1-9])(?:\.|$)' -or -not $m.files) {
        throw 'Unsupported or empty source manifest.'
    }
    $expected = @{}
    foreach ($entry in $m.files) {
        $relative = [string]$entry.path
        $parts = $relative.Split('/')
        if ($relative -ieq 'manifest.json' -or $entry.sha256 -notmatch '^[a-fA-F0-9]{64}$' -or $expected.ContainsKey($relative)) {
            throw 'Invalid or duplicate package entry.'
        }
        foreach ($part in $parts) {
            if ($part -notmatch '^[a-zA-Z0-9_-][a-zA-Z0-9_.-]{0,127}$' -or $part.EndsWith('.') -or
                $part -match '^(?i:con|aux|nul|prn|com[1-9]|lpt[1-9])(?:\.|$)') { throw 'Unsafe package path.' }
        }
        $expected[$relative] = [string]$entry.sha256
    }
    $seen = @{}
    $queue = New-Object 'System.Collections.Generic.Queue[string]'
    $queue.Enqueue($dir.FullName)
    while ($queue.Count -gt 0) {
        foreach ($item in Get-ChildItem -LiteralPath ($queue.Dequeue()) -Force) {
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'Unexpected reparse point in package.' }
            if ($item.PSIsContainer) { $queue.Enqueue($item.FullName); continue }
            $relative = $item.FullName.Substring($dir.FullName.TrimEnd('\').Length+1).Replace('\','/')
            if ($relative -ieq 'manifest.json') { continue }
            if (-not $expected.ContainsKey($relative) -or
                (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash -ne $expected[$relative]) {
                throw 'Unexpected or changed package file.'
            }
            $seen[$relative] = $true
        }
    }
    if ($seen.Count -ne $expected.Count) { throw 'Package files missing.' }
    return $m
}
function Write-State($State,[string]$Path) {
    $temp = Join-Path $Root ('.pointer-' + [Guid]::NewGuid())
    try {
        [IO.File]::WriteAllText($temp, ($State | ConvertTo-Json -Depth 5 -Compress), $Utf8)
        if ([IO.File]::Exists($Path)) {
            $backup = "$temp.backup"
            [IO.File]::Replace($temp,$Path,$backup)
            [IO.File]::Delete($backup)
        }
        else { [IO.File]::Move($temp,$Path) }
    } finally { if ([IO.File]::Exists($temp)) { [IO.File]::Delete($temp) } }
}
function Checked-Release($entry) {
    if ($entry.id -notmatch '^[a-zA-Z0-9][a-zA-Z0-9.-]{0,63}-[a-fA-F0-9]{12}$') { throw 'Invalid managed release ID.' }
    $releasePath = Join-Path $versions $entry.id
    $null = Read-Package $releasePath $entry.sha256
    return $releasePath
}
if ($Action -eq 'Check') {
    $m = Read-Package $Package $ManifestSha256
    @{ result='source package verified'; version=$m.version; mining_started=$false } | ConvertTo-Json -Compress
    return
}
$Root = [IO.Path]::GetFullPath($Root)
$homeRoot = [IO.Path]::GetFullPath($env:LOCALAPPDATA).TrimEnd('\') + '\'
if (-not $Root.StartsWith($homeRoot,[StringComparison]::OrdinalIgnoreCase)) {
    throw 'The managed source directory must be below LOCALAPPDATA.'
}
Assert-PlainAncestors $Root
if ($Action -ne 'Install' -and -not (Test-Path -LiteralPath $Root)) {
    @{ result='no source installation'; mining_started=$false } | ConvertTo-Json -Compress
    return
}
$rootExists = Test-Path -LiteralPath $Root
if (-not $rootExists) { $null = New-Item -ItemType Directory -Path $Root }
$null = Assert-PlainItem $Root $true
$marker = Join-Path $Root '.sidecar-source-v1'
if (-not $rootExists) { [IO.File]::WriteAllText($marker,$Schema,$Utf8) }
$null = Assert-PlainItem $marker $false
if ([IO.File]::ReadAllText($marker) -ne $Schema) { throw 'Unrecognized installation directory.' }
$lockPath = Join-Path $Root '.lifecycle.lock'
if (Test-Path -LiteralPath $lockPath) { $null = Assert-PlainItem $lockPath $false }
$lock = [IO.File]::Open($lockPath,[IO.FileMode]::OpenOrCreate,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
try {
    $versions = Join-Path $Root 'versions'
    if (-not (Test-Path -LiteralPath $versions)) { $null = New-Item -ItemType Directory -Path $versions }
    $null = Assert-PlainItem $versions $true
    $pointer = Join-Path $Root 'active.json'
    $state = @{ active=$null; previous=$null }
    if (Test-Path -LiteralPath $pointer) {
        $null = Assert-PlainItem $pointer $false
        $state = Get-Content -LiteralPath $pointer -Raw | ConvertFrom-Json
    }
    switch ($Action) {
        'Install' {
            Write-Progress -Activity 'Stage Sidecar source' -Status 'Verifying package' -PercentComplete 20
            $m = Read-Package $Package $ManifestSha256
            $entry = @{ id=$m.version+'-'+$ManifestSha256.Substring(0,12).ToLowerInvariant(); sha256=$ManifestSha256 }
            $destination = Join-Path $versions $entry.id
            $temp = Join-Path $versions ('.incoming-' + [Guid]::NewGuid())
            if (-not (Test-Path -LiteralPath $destination)) {
                try {
                    $null = New-Item -ItemType Directory -Path $temp
                    Copy-Item -LiteralPath (Join-Path $Package 'manifest.json') -Destination $temp
                    foreach ($file in $m.files) {
                        $leaf = Join-Path $temp $file.path
                        $parent = Split-Path -Parent $leaf
                        if (-not (Test-Path -LiteralPath $parent)) { $null = New-Item -ItemType Directory -Path $parent -Force }
                        Copy-Item -LiteralPath (Join-Path $Package $file.path) -Destination $leaf
                    }
                    $null = Read-Package $temp $ManifestSha256
                    [IO.Directory]::Move($temp,$destination)
                } finally { if (Test-Path -LiteralPath $temp) { Remove-Item -LiteralPath $temp -Recurse -Force } }
            }
            $null = Checked-Release $entry
            if (-not $state.active -or $state.active.id -ne $entry.id) {
                Write-State @{ active=$entry; previous=$state.active } $pointer
            }
            Write-Progress -Activity 'Stage Sidecar source' -Completed
        }
        'Rollback' {
            if (-not $state.previous) { throw 'No previous verified release.' }
            $null = Checked-Release $state.previous
            Write-State @{ active=$state.previous; previous=$state.active } $pointer
        }
        'Uninstall' {
            if (-not $ConfirmUninstall) { throw 'Use -ConfirmUninstall to remove managed source releases.' }
            $entries = @($state.active, $state.previous) | Where-Object { $_ }
            $paths = @($entries | ForEach-Object { Checked-Release $_ } | Select-Object -Unique)
            if (Test-Path -LiteralPath $pointer) { Remove-Item -LiteralPath $pointer }
            foreach ($path in $paths) { Remove-Item -LiteralPath $path -Recurse -Force }
        }
    }
    @{ result=$Action; active=$(if (Test-Path -LiteralPath $pointer) { (Get-Content -LiteralPath $pointer -Raw | ConvertFrom-Json).active }); mining_started=$false } |
        ConvertTo-Json -Depth 4 -Compress
} finally { $lock.Dispose() }
