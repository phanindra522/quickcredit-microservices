# Start all five HTTP services locally (no Docker), one process per window.
# Prerequisites: repo-root .venv, `pip install -e ./shared-lib`, each service `pip install -r requirements.txt`.
# Run from repo root:  .\scripts\start-all-local.ps1
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$Py = Join-Path $Root ".venv\Scripts\python.exe"
if (-not (Test-Path $Py)) {
    Write-Error "Missing $Py - create the venv at repo root first."
}

Set-Location $Root
$ErrorActionPreference = "Continue"
& $Py -m pip install -e (Join-Path $Root "shared-lib") *> $null
$ErrorActionPreference = "Stop"

$services = @(
    @{ Name = "identity";    Dir = "identity-service";    Port = 8001 },
    @{ Name = "risk";        Dir = "risk-service";        Port = 8002 },
    @{ Name = "compliance";  Dir = "compliance-service";  Port = 8003 },
    @{ Name = "decision";    Dir = "decision-service";    Port = 8004 },
    @{ Name = "api-gateway"; Dir = "api-gateway";         Port = 8000 }
)

foreach ($s in $services) {
    $wd = Join-Path $Root $s.Dir
    $title = "QuickCredit $($s.Name) port $($s.Port)"
    $cmd = "Set-Location '$wd'; `$Host.UI.RawUI.WindowTitle = '$title'; & '$Py' -m uvicorn app.main:app --host 127.0.0.1 --port $($s.Port)"
    Start-Process powershell -ArgumentList "-NoExit", "-Command", $cmd
}

Write-Host "Started 5 services in separate PowerShell windows."
Write-Host "Ports: api-gateway 8000, identity 8001, risk 8002, compliance 8003, decision 8004"
Write-Host 'Gateway docs: http://127.0.0.1:8000/docs'
