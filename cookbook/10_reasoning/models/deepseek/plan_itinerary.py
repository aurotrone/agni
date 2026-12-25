"""
Plan Itinerary
==============

Demonstrates this reasoning cookbook example.
"""

from agni.agent import Agent
from agni.models.deepseek import DeepSeek
from agni.models.openai import OpenAIChat


# ---------------------------------------------------------------------------
# Create Example
# ---------------------------------------------------------------------------
def run_example() -> None:
    # ---------------------------------------------------------------------------
    # Create Agent
    # ---------------------------------------------------------------------------
    task = "Plan an itinerary from Los Angeles to Las Vegas"

    reasoning_agent = Agent(
        model=OpenAIChat(id="gpt-5.6-luna"),
        reasoning_model=DeepSeek(id="deepseek-reasoner"),
        markdown=True,
    )

    # ---------------------------------------------------------------------------
    # Run Agent
    # ---------------------------------------------------------------------------
    if __name__ == "__main__":
        reasoning_agent.print_response(task, stream=True)


# ---------------------------------------------------------------------------
# Run Example
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    run_example()
