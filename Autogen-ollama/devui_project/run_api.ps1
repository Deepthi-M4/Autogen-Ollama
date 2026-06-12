$ErrorActionPreference = "Stop"

.\.venv\Scripts\python.exe generate_team.py
.\.venv\Scripts\python.exe validate_local_model.py
Write-Host "Serving the learning coach API at http://127.0.0.1:8084/docs"
.\.venv\Scripts\autogenstudio.exe serve --team learning_coach_team.json --host 127.0.0.1 --port 8084 --docs
