"""Lesson 6: production-style orchestration with state, review, and hard limits."""

from __future__ import annotations

import asyncio
from dataclasses import asdict, dataclass, field
from typing import Any

from autogen_agentchat.agents import AssistantAgent

from common import create_model_client


@dataclass
class WorkflowState:
    task: str
    research: str = ""
    draft: str = ""
    reviews: list[str] = field(default_factory=list)
    approved: bool = False


def final_text(result: Any) -> str:
    """Extract the final text message from an AutoGen TaskResult."""
    for message in reversed(result.messages):
        content = getattr(message, "content", None)
        if isinstance(content, str):
            return content
    raise RuntimeError("The agent returned no text response.")


async def main() -> None:
    model_client = create_model_client()
    researcher = AssistantAgent(
        name="researcher",
        model_client=model_client,
        system_message=(
            "Identify useful facts and assumptions. You have no web access, so label "
            "uncertain claims and never pretend that you browsed."
        ),
    )
    writer = AssistantAgent(
        name="writer",
        model_client=model_client,
        system_message="Write concise, practical technical explanations.",
    )
    reviewer = AssistantAgent(
        name="reviewer",
        model_client=model_client,
        system_message=(
            "Check correctness, clarity, and unsupported claims. If acceptable, begin "
            "with APPROVED. Otherwise begin with REVISE and list concrete fixes."
        ),
    )

    state = WorkflowState(
        task="Write a short guide explaining when multi-agent systems are worthwhile."
    )

    try:
        research_result = await researcher.run(task=state.task)
        state.research = final_text(research_result)

        draft_result = await writer.run(
            task=f"Task:\n{state.task}\n\nResearch notes:\n{state.research}"
        )
        state.draft = final_text(draft_result)

        # Explicit maximum revisions prevent an unbounded agent loop.
        for _ in range(2):
            review_result = await reviewer.run(
                task=f"Original task:\n{state.task}\n\nDraft:\n{state.draft}"
            )
            review = final_text(review_result)
            state.reviews.append(review)
            if review.lstrip().upper().startswith("APPROVED"):
                state.approved = True
                break

            revision_result = await writer.run(
                task=(
                    f"Revise this draft using the review.\n\nDraft:\n{state.draft}"
                    f"\n\nReview:\n{review}"
                )
            )
            state.draft = final_text(revision_result)

        print("\nFINAL DRAFT\n")
        print(state.draft)
        print("\nWORKFLOW SUMMARY")
        print(asdict(state) | {"research": "[omitted]", "draft": "[shown above]"})
    finally:
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())

