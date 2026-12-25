"""Run `uv pip install openai ddgs yfinance` to install dependencies."""

from agni.agent import Agent
from agni.models.openai import OpenAIChat
from agni.tools.websearch import WebSearchTools
from agni.tools.yfinance import YFinanceTools

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------


agent = Agent(
    model=OpenAIChat(id="gpt-5.6-luna"),
    tools=[WebSearchTools(), YFinanceTools()],
    instructions=["Use tables to display data"],
    markdown=True,
)

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    agent.print_response(
        "Write a thorough report on NVDA, get all financial information and latest news",
        stream=True,
    )
