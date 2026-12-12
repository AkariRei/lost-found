param(
    [ValidateRange(1, 65535)]
    [int]$WebPort = 8000
)

$ErrorActionPreference = 'Stop'
$workspace = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $workspace

$python = Join-Path $workspace '.venv/Scripts/python.exe'
$bin = Join-Path $workspace '.runtime/pg-portable/bin'
$state = Join-Path $workspace '.runtime'
$data = Join-Path $state 'campus-pgdata'
$pgPort = 55432
$envPath = Join-Path $workspace '.env'

if (-not (Test-Path -LiteralPath $python)) { throw 'Create .venv and install requirements-dev.txt. See README.md.' }
if (-not (Test-Path -LiteralPath (Join-Path $bin 'postgres.exe'))) { throw 'Portable PostgreSQL is unavailable. See the PostgreSQL setup in README.md.' }

if (-not (Test-Path -LiteralPath (Join-Path $data 'PG_VERSION'))) {
    if (Test-Path -LiteralPath $envPath) {
        throw 'An existing .env is configured. Start the PostgreSQL database it points to, then launch uvicorn as shown in README.md.'
    }
    $dbPassword = & $python -c 'import secrets; print(secrets.token_hex(24))'
    $jwtSecret = & $python -c 'import secrets; print(secrets.token_hex(32))'
    $passwordFile = Join-Path $state 'init-password'
    Set-Content -LiteralPath $passwordFile -Value $dbPassword -Encoding ascii
    try {
        & (Join-Path $bin 'initdb.exe') -D $data -U campus --auth=scram-sha-256 "--pwfile=$passwordFile" --encoding=UTF8 --locale=C --locale-provider=icu --icu-locale=und
        if ($LASTEXITCODE -ne 0) { throw 'PostgreSQL initialization failed.' }
    } finally {
        Remove-Item -LiteralPath $passwordFile
    }
    @(
        "DATABASE_URL=postgresql+psycopg://campus:${dbPassword}@127.0.0.1:${pgPort}/campus"
        "TEST_DATABASE_URL=postgresql+psycopg://campus:${dbPassword}@127.0.0.1:${pgPort}/campus_test"
        "JWT_SECRET=$jwtSecret"
    ) | Set-Content -LiteralPath $envPath -Encoding ascii
}

if (-not (Test-Path -LiteralPath $envPath)) { throw 'Restore the .env for this local database.' }

& (Join-Path $bin 'pg_ctl.exe') -D $data status | Out-Null
if ($LASTEXITCODE -ne 0) {
    $log = Join-Path $state 'postgres.log'
    & (Join-Path $bin 'pg_ctl.exe') -D $data -l $log -o "-h 127.0.0.1 -p $pgPort" -w start
    if ($LASTEXITCODE -ne 0) { throw "PostgreSQL could not start. See $log." }
}

& $python -m scripts.prepare_local_db
if ($LASTEXITCODE -ne 0) { throw 'Database creation failed.' }
& $python -m alembic upgrade head
if ($LASTEXITCODE -ne 0) { throw 'Alembic migration failed.' }
& $python -m scripts.seed
if ($LASTEXITCODE -ne 0) { throw 'Demo data could not be loaded.' }
& $python -m uvicorn app.main:app --host 127.0.0.1 --port $WebPort
