"""
Hello AgentOS
=============

Serve one persistent agent as a FastAPI application. After the server starts,
open http://localhost:7777/config to inspect the API surface, then connect the
server to the AgentOS control plane at https://os.agni.com.

Prerequisites: OPENAI_API_KEY and internet access to https://docs.agni.com/mcp
Run: .venvs/demo/bin/python cookbook/05_agent_os/basic.py
Try: Open http://localhost:7777/config, then ask "How do I create an AgentOS?"
"""

from agni.agent import Agent
from agni.db.sqlite import SqliteDb
from agni.models.openai import OpenAIResponses
from agni.os import AgentOS
from agni.tools.mcp import MCPTools

# ---------------------------------------------------------------------------
# Create Database
# ---------------------------------------------------------------------------

db = SqliteDb(
    id="hello-agent-os-db",
    db_file="tmp/agent_os.db",
)

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------

agni_assist = Agent(
    id="agni-assist",
    name="Agni Assist",
    model=OpenAIResponses(id="gpt-5.5"),
    db=db,
    tools=[MCPTools(url="https://docs.agni.com/mcp")],
    instructions="Answer questions about Agni using the documentation tools.",
    add_datetime_to_context=True,
    add_history_to_context=True,
    num_history_runs=3,
    markdown=True,
)

# ---------------------------------------------------------------------------
# Create AgentOS
# ---------------------------------------------------------------------------

agent_os = AgentOS(
    id="hello-agent-os",
    description="A minimal AgentOS with one persistent agent.",
    agents=[agni_assist],
)
app = agent_os.get_app()

# ---------------------------------------------------------------------------
# Run AgentOS
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    agent_os.serve(app="basic:app", reload=True)
