param(
  [string]$OutDir = "dist-exe"
)

$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
Set-Location $repo

if (-not (Test-Path ".venv\Scripts\python.exe")) {
  throw "Python virtual environment not found."
}

& .\.venv\Scripts\python.exe -m pip install -e .[packaging,ui]

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

# API exe
& .\.venv\Scripts\python.exe -m PyInstaller --onefile --name agv3-api --distpath $OutDir src/agv3/main.py

# UI launcher exe (desktop GUI)
& .\.venv\Scripts\python.exe -m PyInstaller --onefile --name agv3-ui --distpath $OutDir scripts/ui_entry.py

Write-Host "Build completed. Output folder: $OutDir"
