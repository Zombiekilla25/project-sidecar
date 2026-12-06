$ErrorActionPreference='Stop'
$ProgressPreference='SilentlyContinue'
$installed=Get-ItemProperty -LiteralPath 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion'
$vswhere=Join-Path ${env:ProgramFiles(x86)} 'Microsoft Visual Studio\Installer\vswhere.exe'
$vs=if(Test-Path $vswhere){ & $vswhere -latest -products '*' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath | Select-Object -First 1 }
$vc=if($vs){ Join-Path $vs 'VC\Auxiliary\Build\vcvars64.bat' }
$compiler=$null
if($vc -and (Test-Path -LiteralPath $vc)) {
    $call='call "'+$vc+'" >nul && where cl && where link'
    $resolved=@(& cmd.exe /d /s /c $call 2>$null)
    $compiler=@{exit=$LASTEXITCODE;cl_found=[bool]($resolved -match '(?i)\\cl\.exe$');link_found=[bool]($resolved -match '(?i)\\link\.exe$')}
}
$python=@(Get-Command python.exe -CommandType Application -All -ErrorAction SilentlyContinue | Where-Object { $_.Source -notmatch '(?i)\\WindowsApps\\' })
$versions=@(foreach($app in $python){ & $app.Source --version 2>$null })
$sdk=@(Get-ChildItem -LiteralPath "${env:ProgramFiles(x86)}\Windows Kits\10\Include" -Directory -ErrorAction SilentlyContinue |
    Where-Object { Test-Path (Join-Path $_.FullName 'um\Windows.h') } | Select-Object -ExpandProperty Name)
[ordered]@{display_version=$installed.DisplayVersion;build=$installed.CurrentBuild;execution_policy=(Get-ExecutionPolicy);
    policy_scopes=@(Get-ExecutionPolicy -List | ForEach-Object { @{scope=[string]$_.Scope;policy=[string]$_.ExecutionPolicy} });
    developer_tools=$compiler;windows_sdk_headers=$sdk;native_python_versions=$versions;compile_started=$false} |
    ConvertTo-Json -Depth 6 -Compress
