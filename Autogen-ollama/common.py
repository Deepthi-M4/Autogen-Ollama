"""Shared configuration for all AutoGen + Ollama lessons."""

from __future__ import annotations

import os

from autogen_ext.models.ollama import OllamaChatCompletionClient


def create_model_client() -> OllamaChatCompletionClient:
    """Create a consistently configured local Ollama model client."""
    return OllamaChatCompletionClient(
        model=os.getenv("OLLAMA_MODEL", "mistral:latest"),
        host=os.getenv("OLLAMA_HOST", "http://localhost:11434"),
        options={
            "temperature": 0.2,
            "num_ctx": 4096,
            "num_predict": 384,
        },
        model_info={
            "vision": False,
            "function_calling": True,
            "json_output": True,
            "structured_output": True,
            "family": "mistral",
        },
    )
