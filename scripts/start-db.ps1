$ErrorActionPreference = 'Stop'
$cpnsRoot = Split-Path -Parent $PSScriptRoot
$cpnsData = Join-Path $cpnsRoot '.tools\postgres'
$cpnsPgBin = 'C:\Program Files\PostgreSQL\18\bin'
if (-not (Test-Path -LiteralPath (Join-Path $cpnsData 'PG_VERSION'))) {
    throw 'Database lokal belum disiapkan. Ikuti README atau gunakan DATABASE_URL PostgreSQL milik Anda.'
}
& "$cpnsPgBin\pg_ctl.exe" -D $cpnsData status *> $null
if ($LASTEXITCODE -ne 0) {
    & "$cpnsPgBin\pg_ctl.exe" -D $cpnsData -l (Join-Path $cpnsRoot '.tools\postgres.log') -o '-h 127.0.0.1 -p 55432' -w start
    if ($LASTEXITCODE -ne 0) { throw 'PostgreSQL lokal gagal dimulai.' }
}
Write-Output 'Database lokal siap di 127.0.0.1:55432.'
