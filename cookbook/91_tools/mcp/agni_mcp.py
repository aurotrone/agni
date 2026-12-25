"""
Agni Mcp
=============================

Demonstrates agni mcp.
"""

import asyncio

from agni.agent import Agent
from agni.models.anthropic import Claude
from agni.tools.mcp import MCPTools

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------


async def run_agent(message: str) -> None:
    async with MCPTools(
        transport="streamable-http", url="https://docs.agni.com/mcp"
    ) as agni_mcp_server:
        agent = Agent(
            model=Claude(id="claude-sonnet-4-5"),
            tools=[agni_mcp_server],
            markdown=True,
        )
        await agent.aprint_response(input=message, stream=True)


# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    asyncio.run(run_agent("What is Agni?"))
