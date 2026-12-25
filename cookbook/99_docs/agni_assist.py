from agni.agent import Agent
from agni.db.sqlite import SqliteDb
from agni.os import AgentOS
from agni.tools.mcp import MCPTools

db = SqliteDb(db_file="agni.db")

agent = Agent(
    id="agni-assist",
    name="Agni Assist",
    model="openai:gpt-6.1-terra",
    tools=[MCPTools(url="https://mcp.agni.com")],
    instructions=[
        "Search the Agni docs before answering questions about Agni.",
        "Include a short code example when useful and link to the docs you used.",
    ],
    add_history_to_context=True,
    num_history_runs=3,
    db=db,
)

agent_os = AgentOS(
    db=db,
    tracing=True,
    agents=[agent],
)

app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="agni_assist:app")
