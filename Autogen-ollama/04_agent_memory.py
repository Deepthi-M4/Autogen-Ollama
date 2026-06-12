"""Lesson 4: add explicit memory that is injected into the agent context."""

import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_core.memory import ListMemory, MemoryContent, MemoryMimeType

from common import create_model_client


async def main() -> None:
    model_client = create_model_client()
    learner_memory = ListMemory(
        memory_contents=[
            MemoryContent(
                content=(
                    "The learner is named Uzair, knows Python basics, prefers concise "
                    "examples, and is currently learning AI agents."
                ),
                mime_type=MemoryMimeType.TEXT,
            )
        ]
    )
    tutor = AssistantAgent(
        name="memory_tutor",
        model_client=model_client,
        memory=[learner_memory],
        system_message=(
            "Personalize lessons using relevant learner memory. Do not mention that "
            "memory was injected unless asked."
        ),
    )

    try:
        await Console(tutor.run_stream(task="What should I learn next? Give me a mini lesson."))
    finally:
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())

