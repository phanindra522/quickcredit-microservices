# Stops whatever is listening on TCP 8002, then starts this repo's risk-service with .venv.
# Run from repo root:  .\scripts\start-risk-local.ps1
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

$Py = Join-Path $Root ".venv\Scripts\python.exe"
if (-not (Test-Path $Py)) {
    Write-Error "Missing $Py — create the venv and run: pip install -e ./shared-lib"
}

Get-NetTCPConnection -LocalPort 8002 -State Listen -ErrorAction SilentlyContinue |
    ForEach-Object { $_.OwningProcess } | Sort-Object -Unique |
    ForEach-Object {
        Write-Host "Stopping PID $_ (was using port 8002)"
        Stop-Process -Id $_ -Force -ErrorAction SilentlyContinue
    }

Set-Location (Join-Path $Root "risk-service")
Write-Host "Starting risk-service on http://127.0.0.1:8002 (policy cibil_only_v2)"
& $Py -m uvicorn app.main:app --host 127.0.0.1 --port 8002
