$ErrorActionPreference = "Stop"

$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

if (-not (Test-Path $python)) {
    throw "Virtual environment not found: $python"
}

& $python -m pip install pyinstaller

& $python -m PyInstaller `
    --onefile `
    --name "MediGuideAI" `
    --collect-all google `
    --collect-all google.genai `
    main.py

$distDir = Join-Path $PSScriptRoot "dist"
$dataDir = Join-Path $distDir "data"

New-Item -ItemType Directory -Force -Path $dataDir | Out-Null
Copy-Item -LiteralPath (Join-Path $PSScriptRoot ".env.example") -Destination (Join-Path $distDir ".env.example") -Force

Write-Host ""
Write-Host "Build complete:"
Write-Host "  EXE:  $distDir\MediGuideAI.exe"
Write-Host "  ENV:  place .env next to the EXE"
Write-Host "  DB:   the EXE will create .\data\mediguide.db next to itself"
