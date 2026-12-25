"""
Use JSON files as the database for an Agent.
Useful for simple demos where performance is not critical.

Run `uv pip install ddgs openai` to install dependencies."""

from agni.agent import Agent
from agni.db.json import JsonDb
from agni.models.openai import OpenAIChat
from agni.tools.websearch import WebSearchTools

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
db = JsonDb(db_path="tmp/json_db")

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------
agent = Agent(
    model=OpenAIChat(id="gpt-5.2"),
    db=db,
    session_id="session_storage",
    tools=[WebSearchTools()],
    add_history_to_context=True,
    num_history_runs=3,
)

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    agent.print_response("How many people live in France?")
    agent.print_response("What is their national anthem called?")
    agent.print_response("What have we been talking about?")
