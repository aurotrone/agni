"""
Jinareader Tools
=============================

Demonstrates jinareader tools.
"""

from agni.agent import Agent
from agni.tools.jina import JinaReaderTools

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------


agent = Agent(tools=[JinaReaderTools()])

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    agent.print_response("Summarize: https://github.com/agni-agi/agni")
