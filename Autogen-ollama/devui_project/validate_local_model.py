"""Fail fast when Ollama or the generated local-only team is misconfigured."""

from __future__ import annotations

import asyncio
import json
import os
from pathlib import Path
from typing import Any

from autogen_core.models import UserMessage
from autogen_ext.models.ollama import OllamaChatCompletionClient


TEAM_FILE = Path(__file__).with_name("learning_coach_team.json")


def find_providers(value: Any) -> list[str]:
    providers: list[str] = []
    if isinstance(value, dict):
        provider = value.get("provider")
        if isinstance(provider, str):
            providers.append(provider)
        for child in value.values():
            providers.extend(find_providers(child))
    elif isinstance(value, list):
        for child in value:
            providers.extend(find_providers(child))
    return providers


async def main() -> None:
    config = json.loads(TEAM_FILE.read_text(encoding="utf-8"))
    providers = find_providers(config)
    remote_models = [provider for provider in providers if ".models.openai." in provider]
    ollama_models = [provider for provider in providers if ".models.ollama." in provider]

    if remote_models:
        raise RuntimeError(f"Remote OpenAI model providers found: {remote_models}")
    if len(ollama_models) != 2:
        raise RuntimeError(f"Expected two Ollama model clients, found {len(ollama_models)}.")

    model = os.getenv("OLLAMA_MODEL", "mistral:latest")
    client = OllamaChatCompletionClient(
        model=model,
        host=os.getenv("OLLAMA_HOST", "http://localhost:11434"),
        options={"temperature": 0, "num_ctx": 2048, "num_predict": 12},
        model_info={
            "vision": False,
            "function_calling": True,
            "json_output": True,
            "family": model.split(":", 1)[0],
        },
    )
    try:
        response = await client.create(
            [UserMessage(content="Reply with exactly: LOCAL MODEL READY", source="preflight")]
        )
        print(f"Ollama connection successful: {model}")
        print(f"Model response: {response.content}")
        print("Generated team contains only Ollama model providers.")
    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(main())
