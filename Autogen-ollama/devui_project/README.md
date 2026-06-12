# Local Learning Coach DevUI

This small project uses AutoGen Studio as a developer UI for a bounded,
two-agent learning coach powered by local `mistral:latest`.

## Agents

- `learning_planner`: creates a focused plan with measurable outcomes
- `quality_reviewer`: finds gaps and approves a strong plan

The team stops when the reviewer writes `APPROVED` or after two agent turns.
The small output cap is intentional because `mistral:latest` runs on CPU here.

## Run The Developer UI

Ensure Ollama is running and the model exists:

```powershell
ollama serve
ollama pull mistral:latest
```

Launch Studio:

```powershell
cd autogen_ollama_course\devui_project
.\run_devui.ps1
```

At `http://127.0.0.1:8081`:

1. Open **Playground**.
2. Use the automatically configured **LOCAL Ollama Learning Coach** team.
3. Try:

```text
Create a five-day plan to learn tool-calling agents. I know basic Python
and can study for 45 minutes per day.
```

## Serve It As An API

```powershell
.\run_api.ps1
```

Open `http://127.0.0.1:8084/docs` for the generated API documentation.

## Compatibility Note

AutoGen Studio `0.4.2.2` currently requires AgentChat and AutoGen Extensions
below `0.6`. This project therefore uses its own `.venv` and `0.5.7` packages.
The parent course remains on the newer `0.7.5` API.

The launch script also keeps Studio's temporary home/config files inside this
project rather than writing them into the global Windows user profile.

## Select A Different Local Model

Only use models listed by `ollama list`. For example:

```powershell
$env:OLLAMA_MODEL = "qwen3:8b"
.\run_devui.ps1
```

`mistral:latest` and `qwen3:8b` support tools on this machine. The launch script
runs a local-model preflight and rejects generated configurations containing an
OpenAI model provider.

## Why You Saw An OpenAI API-Key Error

Studio executed its automatically created default OpenAI-backed team instead of
the generated local team.
The generated `learning_coach_team.json` contains two
`OllamaChatCompletionClient` components and no OpenAI model component. The
launcher now replaces Studio's bundled default team in the local Studio database
before Playground can be used.
