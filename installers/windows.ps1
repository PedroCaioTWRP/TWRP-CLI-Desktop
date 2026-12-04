$ErrorActionPreference = "Stop"

$Project = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$Python = Get-Command python -ErrorAction SilentlyContinue

if (-not $Python) {
    Write-Host "Python 3 não encontrado. Instale Python primeiro."
    exit 1
}

python -m venv "$Project\.venv"

& "$Project\.venv\Scripts\python.exe" -m pip install --upgrade pip
& "$Project\.venv\Scripts\pip.exe" install -r "$Project\requirements.txt"

Write-Host ""
Write-Host "Instalação concluída."
Write-Host "Para iniciar:"
Write-Host "python `"$Project\twrp_desktop.py`""
