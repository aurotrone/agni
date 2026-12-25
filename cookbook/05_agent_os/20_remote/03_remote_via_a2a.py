"""
Call Agni and Google ADK Agents through A2A
===========================================

The Agni peer serves A2A JSON-RPC on one endpoint per entity while Google ADK
serves it at the server root. RemoteAgent maps both responses into Agni RunOutput.

Prerequisites: start `servers/a2a_server.py` and `servers/adk_server.py`; set OPENAI_API_KEY and GOOGLE_API_KEY
Run: .venvs/demo/bin/python cookbook/05_agent_os/20_remote/03_remote_via_a2a.py
Try: compare the Agni Agent card fields with the Google ADK response
"""

import asyncio

from agni.agent import RemoteAgent

# ---------------------------------------------------------------------------
# Create A2A Remote Agents
# ---------------------------------------------------------------------------

agni_a2a_agent = RemoteAgent(
    base_url="http://127.0.0.1:7781/a2a/agents/a2a-assistant",
    agent_id="a2a-assistant",
    protocol="a2a",
)

adk_a2a_agent = RemoteAgent(
    base_url="http://127.0.0.1:8001",
    agent_id="facts_agent",
    protocol="a2a",
)

# ---------------------------------------------------------------------------
# Run A2A Remote Agents
# ---------------------------------------------------------------------------


async def run_a2a_agents() -> None:
    """Inspect the Agni peer, then call both A2A servers."""
    config = await agni_a2a_agent.get_agent_config()
    print(f"Agni A2A Agent: {config.id} ({config.name})")
    print(config.description)

    agni_response = await agni_a2a_agent.arun(
        "Use the calculator to add 19 and 23.",
        session_id="agni-a2a-session",
    )
    print(f"\nAgno A2A run: {agni_response.run_id}")
    print(agni_response.content)

    adk_response = await adk_a2a_agent.arun(
        "Share one durable fact about Saturn.",
        session_id="adk-a2a-session",
    )
    print(f"\nGoogle ADK A2A run: {adk_response.run_id}")
    print(adk_response.content)


if __name__ == "__main__":
    asyncio.run(run_a2a_agents())
