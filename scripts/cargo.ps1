param([Parameter(ValueFromRemainingArguments=$true)][string[]]$CargoArgs)
$ErrorActionPreference = 'Stop'
$env:PATH = "$env:USERPROFILE\.cargo\bin;$env:PATH"
$cpnsVcRoot = 'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Tools\MSVC'
$cpnsSdkRoot = 'C:\Program Files (x86)\Windows Kits\10'
$cpnsVc = Get-ChildItem -LiteralPath $cpnsVcRoot -Directory -ErrorAction SilentlyContinue | Sort-Object Name -Descending | Select-Object -First 1
$cpnsSdk = Get-ChildItem -LiteralPath "$cpnsSdkRoot\Lib" -Directory -ErrorAction SilentlyContinue | Sort-Object Name -Descending | Select-Object -First 1
if ($cpnsVc -and $cpnsSdk) {
    $cpnsCompiler = Join-Path $cpnsVc.FullName 'bin\Hostx64\x64'
    $env:PATH = "$cpnsCompiler;$cpnsSdkRoot\bin\$($cpnsSdk.Name)\x64;$env:PATH"
    $env:LIB = "$($cpnsVc.FullName)\lib\x64;$($cpnsSdk.FullName)\ucrt\x64;$($cpnsSdk.FullName)\um\x64"
    $env:INCLUDE = "$($cpnsVc.FullName)\include;$cpnsSdkRoot\Include\$($cpnsSdk.Name)\ucrt;$cpnsSdkRoot\Include\$($cpnsSdk.Name)\shared;$cpnsSdkRoot\Include\$($cpnsSdk.Name)\um"
    $env:CARGO_TARGET_X86_64_PC_WINDOWS_MSVC_LINKER = Join-Path $cpnsCompiler 'link.exe'
    $env:CC = Join-Path $cpnsCompiler 'cl.exe'
}
$env:CARGO_INCREMENTAL = '0'
$env:CARGO_BUILD_JOBS = '2'
$env:CARGO_PROFILE_DEV_DEBUG = '0'
$env:CARGO_PROFILE_TEST_DEBUG = '0'
Push-Location (Join-Path $PSScriptRoot '..\backend')
try { & cargo @CargoArgs; $cpnsExitCode = $LASTEXITCODE } finally { Pop-Location }
exit $cpnsExitCode
