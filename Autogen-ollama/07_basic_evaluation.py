"""Lesson 7: a tiny repeatable evaluation instead of judging one demo by feel."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass

from autogen_agentchat.agents import AssistantAgent

from common import create_model_client


@dataclass(frozen=True)
class EvalCase:
    prompt: str
    required_terms: tuple[str, ...]


CASES = [
    EvalCase(
        prompt="In one sentence, define an AI agent.",
        required_terms=("model", "tool"),
    ),
    EvalCase(
        prompt="Name two reasons to limit an agent's number of turns.",
        required_terms=("cost", "loop"),
    ),
]


async def main() -> None:
    model_client = create_model_client()
    evaluator_target = AssistantAgent(
        name="evaluated_tutor",
        model_client=model_client,
        system_message="Answer accurately and concisely using standard AI engineering terms.",
    )

    passed = 0
    try:
        for case in CASES:
            result = await evaluator_target.run(task=case.prompt)
            answer = str(result.messages[-1].content)
            missing = [term for term in case.required_terms if term not in answer.lower()]
            ok = not missing
            passed += int(ok)
            print(f"{'PASS' if ok else 'FAIL'}: {case.prompt}")
            print(f"Answer: {answer}")
            if missing:
                print(f"Missing expected terms: {missing}")
            print()
    finally:
        await model_client.close()

    print(f"Score: {passed}/{len(CASES)}")


if __name__ == "__main__":
    asyncio.run(main())

