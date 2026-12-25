"""
Synthorai Tool Use
==================

Cookbook example for `synthorai/tool_use.py`.
"""

from agni.agent import Agent
from agni.models.synthorai import Synthorai
from agni.tools.websearch import WebSearchTools

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------

agent = Agent(
    model=Synthorai(id="claude-opus-5"),
    markdown=True,
    tools=[WebSearchTools()],
)

agent.print_response("What is happening in France?", stream=True)

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    pass
