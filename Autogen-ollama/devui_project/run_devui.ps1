$ErrorActionPreference = "Stop"

if (-not (Test-Path ".venv\Scripts\autogenstudio.exe")) {
    Write-Host "Creating isolated Studio environment..."
    C:\Users\Uzair\Miniconda3\python.exe -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
}

.\.venv\Scripts\python.exe generate_team.py
Write-Host "Validating local Ollama model and generated team..."
.\.venv\Scripts\python.exe validate_local_model.py
Write-Host "Opening AutoGen Studio at http://127.0.0.1:8081"
Write-Host "The bundled OpenAI demo team will be replaced with the local Ollama team."

# Studio writes one temporary config file under the effective home directory.
# Keep it inside this isolated project instead of the user's global profile.
$env:HOME = (Get-Location).Path
$env:USERPROFILE = (Get-Location).Path

$studio = Start-Process `
    -FilePath ".\.venv\Scripts\autogenstudio.exe" `
    -ArgumentList @("ui", "--appdir", ".studio-local", "--host", "127.0.0.1", "--port", "8081") `
    -WorkingDirectory (Get-Location) `
    -WindowStyle Hidden `
    -PassThru

try {
    .\.venv\Scripts\python.exe seed_local_studio.py
    Write-Host ""
    Write-Host "Ready: open http://127.0.0.1:8081"
    Write-Host "The default Playground team is now LOCAL Ollama Learning Coach."
    Write-Host "Press Ctrl+C here to stop Studio."
    Wait-Process -Id $studio.Id
}
finally {
    Stop-Process -Id $studio.Id -Force -ErrorAction SilentlyContinue
}
