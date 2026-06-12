"""Generate a Studio-compatible local Ollama team configuration."""

from __future__ import annotations

import json
import os
from pathlib import Path

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination, TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_ext.models.ollama import OllamaChatCompletionClient


OUTPUT = Path(__file__).with_name("learning_coach_team.json")


def build_team() -> RoundRobinGroupChat:
    model = os.getenv("OLLAMA_MODEL", "mistral:latest")
    model_client = OllamaChatCompletionClient(
        model=model,
        host=os.getenv("OLLAMA_HOST", "http://localhost:11434"),
        options={"temperature": 0.2, "num_ctx": 2048, "num_predict": 96},
        model_info={
            "vision": False,
            "function_calling": True,
            "json_output": True,
            "family": model.split(":", 1)[0],
        },
    )

    planner = AssistantAgent(
        name="learning_planner",
        description="Creates focused, realistic learning plans.",
        model_client=model_client,
        system_message=(
            "You are a practical learning planner specializing in Microsoft AutoGen "
            "AgentChat, the Python framework for AI agents. Never discuss the unrelated "
            "C++ AutoGen project. Turn the user's goal into a "
            "short plan with prerequisites, daily tasks, and a measurable outcome. "
            "Keep the response below 120 words. Ask the reviewer to check the plan. "
            "Never write APPROVED."
        ),
    )
    reviewer = AssistantAgent(
        name="quality_reviewer",
        description="Reviews plans for clarity, feasibility, and measurable outcomes.",
        model_client=model_client,
        system_message=(
            "Review plans about Microsoft AutoGen AgentChat, the Python AI-agent "
            "framework. Reject references to the unrelated C++ AutoGen project. "
            "Begin with APPROVED when the plan is relevant, then give at most 50 words "
            "of useful feedback."
        ),
    )

    return RoundRobinGroupChat(
        participants=[planner, reviewer],
        termination_condition=(
            TextMentionTermination("APPROVED") | MaxMessageTermination(3)
        ),
        max_turns=2,
    )


def main() -> None:
    config = build_team().dump_component().model_dump(mode="json")
    config["label"] = "LOCAL Ollama Learning Coach"
    config["description"] = "Local-only planner and reviewer team powered by Ollama."
    config["config"]["participants"][0]["label"] = "LOCAL Ollama Learning Planner"
    config["config"]["participants"][1]["label"] = "LOCAL Ollama Quality Reviewer"
    OUTPUT.write_text(json.dumps(config, indent=2), encoding="utf-8")
    print(f"Generated {OUTPUT.name}")


if __name__ == "__main__":
    main()
