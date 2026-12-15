$ErrorActionPreference = 'Stop'
$cpnsRoot = Split-Path -Parent $PSScriptRoot
& 'C:\Program Files\PostgreSQL\18\bin\pg_ctl.exe' -D (Join-Path $cpnsRoot '.tools\postgres') -m fast -w stop
exit $LASTEXITCODE
