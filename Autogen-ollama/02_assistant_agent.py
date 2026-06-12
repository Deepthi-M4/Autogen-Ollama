"""Lesson 2: wrap the model in an AssistantAgent and stream its response."""

import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console

from common import create_model_client


async def main() -> None:
    model_client = create_model_client()
    agent = AssistantAgent(
        name="python_tutor",
        model_client=model_client,
        system_message=(
            "You are a patient Python tutor. Explain ideas with one small example. "
            "Do not assume the learner already knows advanced terminology."
        ),
        model_client_stream=True,
    )

    try:
        await Console(
            agent.run_stream(
                task="Teach me Python decorators using a simple timing decorator."
            )
        )
    finally:
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())

