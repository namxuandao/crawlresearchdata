param(
  [int]$ApiPort = 3000,
  [int]$UiPort = 8501
)

$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
Set-Location $repo

if (-not (Test-Path ".venv\Scripts\python.exe")) {
  throw "Python virtual environment not found. Run: python -m venv .venv"
}

Write-Host "[agv3] Starting API on port $ApiPort ..."
$apiCmd = "Set-Location '$repo'; `$env:PORT='$ApiPort'; .\.venv\Scripts\python.exe -m agv3.main"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $apiCmd | Out-Null

Start-Sleep -Seconds 2

Write-Host "[agv3] Starting UI on port $UiPort ..."
& .\.venv\Scripts\python.exe -m streamlit run src/agv3/ui/dashboard.py --server.port $UiPort
