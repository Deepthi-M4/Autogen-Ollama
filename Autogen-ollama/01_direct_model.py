"""Lesson 1: make a direct model call without creating an agent."""

import asyncio

from autogen_core.models import UserMessage

from common import create_model_client


async def main() -> None:
    model_client = create_model_client()
    try:
        response = await model_client.create(
            [
                UserMessage(
                    content=(
                        "Explain the difference between a large language model (LLM) "
                        "and an AI agent in exactly 3 concise bullets."
                    ),
                    source="student",
                )
            ]
        )
        print(response.content)
    finally:
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())
