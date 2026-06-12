"""Lesson 5: coordinate specialized agents with bounded team termination."""

import asyncio

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.conditions import MaxMessageTermination, TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console

from common import create_model_client


async def main() -> None:
    model_client = create_model_client()
    planner = AssistantAgent(
        name="planner",
        model_client=model_client,
        description="Breaks a learning goal into a practical plan.",
        system_message=(
            "Create a short actionable plan. Ask the reviewer to check it. "
            "Do not say APPROVED."
        ),
    )
    reviewer = AssistantAgent(
        name="reviewer",
        model_client=model_client,
        description="Checks plans for clarity, realism, and missing prerequisites.",
        system_message=(
            "Review the plan. Suggest specific corrections when needed. "
            "When it is strong enough, end with APPROVED."
        ),
    )
    termination = TextMentionTermination("APPROVED") | MaxMessageTermination(8)
    team = RoundRobinGroupChat(
        participants=[planner, reviewer],
        termination_condition=termination,
    )

    try:
        await Console(
            team.run_stream(
                task="Create a 7-day beginner plan for learning AutoGen with Ollama."
            )
        )
    finally:
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())

