# AutoGen Basics to Advanced with Ollama Mistral

This mini-course uses the current AutoGen AgentChat API and a fully local
`mistral:latest` model served by Ollama.

## What You Will Learn

| Lesson | Concept |
|---|---|
| `01_direct_model.py` | Direct model-client call |
| `02_assistant_agent.py` | AssistantAgent and streaming |
| `03_tool_using_agent.py` | Typed tools and tool-use reflection |
| `04_agent_memory.py` | Explicit agent memory |
| `05_multi_agent_team.py` | Specialized agents and bounded termination |
| `06_advanced_bounded_workflow.py` | State, review gates, and bounded revisions |
| `07_basic_evaluation.py` | Small repeatable behavioral evaluation |

Also included:

- `FRAMEWORK_DECISION_GUIDE.md`: AgentChat vs LangChain vs LangGraph
- `devui_project/`: AutoGen Studio developer UI with a local learning-coach team

## Setup

Use Python 3.11-3.13 for the smoothest package compatibility.

```powershell
cd autogen_ollama_course
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
ollama pull mistral:latest
```

Ensure Ollama is running:

```powershell
ollama serve
```

In another terminal, run lessons in order:

```powershell
python 01_direct_model.py
python 02_assistant_agent.py
python 03_tool_using_agent.py
python 04_agent_memory.py
python 05_multi_agent_team.py
python 06_advanced_bounded_workflow.py
python 07_basic_evaluation.py
```

To use another local model or Ollama server:

```powershell
$env:OLLAMA_MODEL = "qwen3:8b"
$env:OLLAMA_HOST = "http://localhost:11434"
python 01_direct_model.py
```

## Design Lessons

- Use a plain model call when no autonomous decisions are needed.
- Give tools narrow typed inputs and deterministic behavior.
- Return verified high-risk results directly instead of asking the model to reinterpret them.
- Give each agent one bounded responsibility.
- Always define termination conditions and hard turn/revision limits.
- Cap generated tokens; local CPU inference can otherwise run for a long time.
- Treat model output as untrusted when it can trigger real-world actions.
- Evaluate repeated behavior; one impressive response proves very little.

## Troubleshooting

- `Connection refused`: start Ollama with `ollama serve`.
- `model not found`: run `ollama pull mistral:latest`.
- Tool calls are unreliable: try a stronger tool-capable local model, lower
  temperature, and make tool descriptions more explicit.
- Dependency issues on Python 3.14: create a Python 3.11-3.13 virtual environment.
