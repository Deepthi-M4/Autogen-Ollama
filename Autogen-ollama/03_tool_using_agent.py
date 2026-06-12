"""Lesson 3: let an agent decide when to call deterministic Python tools."""

import asyncio
from typing import Literal

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console

from common import create_model_client


def check_order(
    product: Literal["keyboard", "mouse", "monitor"],
    quantity: int,
    unit_price: float,
    discount_percent: float = 0,
) -> str:
    """Check stock and return the verified total for a proposed order."""
    inventory = {"keyboard": 12, "mouse": 25, "monitor": 4}
    available = inventory[product]
    if quantity > available:
        return f"Order rejected: requested {quantity} {product}(s), but only {available} are in stock."

    total = round(unit_price * quantity * (1 - discount_percent / 100), 2)
    return (
        f"Order approved: {available} {product}(s) are in stock; "
        f"the verified discounted total is ${total:.2f}."
    )


async def main() -> None:
    model_client = create_model_client()
    sales_agent = AssistantAgent(
        name="sales_assistant",
        model_client=model_client,
        tools=[check_order],
        # Return the deterministic tool result directly. A second LLM pass could
        # accidentally alter verified inventory or arithmetic.
        reflect_on_tool_use=False,
        max_tool_iterations=1,
        system_message=(
            "You help with store questions. Always call check_order for order "
            "questions. Never calculate or invent inventory yourself."
        ),
    )

    try:
        await Console(
            sales_agent.run_stream(
                task=(
                    "Do we have enough keyboards for an order of 8? "
                    "If yes, calculate the total at $49.99 each with a 10% discount."
                )
            )
        )
    finally:
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())
