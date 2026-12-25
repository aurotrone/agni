"""
Show Agent Reasoning on Microsoft Teams
=======================================

Enable the Teams interface's show_reasoning option. ReasoningTools gives the
Agent think and analyze steps, and the interface sends them ahead of the
Agent's final response.

Prerequisites: OPENAI_API_KEY and the MICROSOFT_APP_* credentials in README.md
Run: .venvs/demo/bin/python cookbook/05_agent_os/33_msteams/reasoning_agent.py
Try in Teams: Ask "Compare response caching and request batching for reducing API latency."
"""

from agni.agent import Agent
from agni.db.sqlite import SqliteDb
from agni.models.openai import OpenAIResponses
from agni.os import AgentOS
from agni.os.interfaces.msteams import MSTeams
from agni.tools.reasoning import ReasoningTools

# ---------------------------------------------------------------------------
# Create the Reasoning Teams AgentOS
# ---------------------------------------------------------------------------

db = SqliteDb(
    id="msteams-reasoning-db",
    db_file="tmp/msteams_reasoning.db",
)

reasoning_agent = Agent(
    id="msteams-reasoning-agent",
    name="Teams Reasoning Agent",
    model=OpenAIResponses(id="gpt-5.5"),
    db=db,
    tools=[ReasoningTools(add_instructions=True)],
    instructions=[
        "Compare the alternatives carefully.",
        "Keep reasoning focused and the final answer concise.",
    ],
    add_history_to_context=True,
    num_history_runs=3,
)

agent_os = AgentOS(
    id="msteams-reasoning-os",
    description="AgentOS that shows reasoning steps through Microsoft Teams.",
    agents=[reasoning_agent],
    interfaces=[
        MSTeams(
            agent=reasoning_agent,
            show_reasoning=True,
        )
    ],
)
app = agent_os.get_app()

# ---------------------------------------------------------------------------
# Run the Reasoning Teams Server
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    agent_os.serve(app=app)
