"""
Reasoning Effort
================

Demonstrates this reasoning cookbook example.
"""

from agni.agent import Agent
from agni.models.openai import OpenAIResponses
from agni.tools.websearch import WebSearchTools


# ---------------------------------------------------------------------------
# Create Example
# ---------------------------------------------------------------------------
def run_example() -> None:
    agent = Agent(
        model=OpenAIResponses(id="gpt-5.6-sol", reasoning_effort="high"),
        tools=[WebSearchTools(enable_news=False)],
        instructions="Use tables to display data.",
        markdown=True,
    )

    agent.print_response("Write a report comparing NVDA to TSLA", stream=True)


# ---------------------------------------------------------------------------
# Run Example
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    run_example()
