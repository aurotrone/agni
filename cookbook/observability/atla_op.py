"""
Atla Observability Integration
==============================

Demonstrates adding Atla observability to an Agni agent.
"""

from os import getenv

from agni.agent import Agent
from agni.models.openai import OpenAIChat
from agni.tools.websearch import WebSearchTools
from atla_insights import configure, instrument_agni

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
configure(token=getenv("ATLA_API_KEY"))


# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------
agent = Agent(
    name="Stock Price Agent",
    model=OpenAIChat(id="gpt-5.6-luna"),
    tools=[WebSearchTools()],
    instructions="You are a stock price agent. Answer questions in the style of a stock analyst.",
)


# ---------------------------------------------------------------------------
# Run Example
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # Instrument and run
    with instrument_agni("openai"):
        agent.print_response("What are the latest news about the stock market?")
