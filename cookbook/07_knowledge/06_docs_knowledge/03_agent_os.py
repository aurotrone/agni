"""Serve an indexed site with AgentOS."""

from os import environ

from agni.agent import Agent
from agni.db.postgres import PostgresDb
from agni.knowledge import DocsKnowledge
from agni.os import AgentOS

# ---------------------------------------------------------------------------
# Create documentation knowledge
# ---------------------------------------------------------------------------

db = PostgresDb(db_url=environ["DB_URL"])
docs = DocsKnowledge(db=db, url=environ["DOCS_URL"])
agent = Agent(
    name="Docs Agent",
    model="openai:gpt-6.1-terra",
    knowledge=docs,
    search_knowledge=True,
)
agent_os = AgentOS(db=db, agents=[agent], knowledge=[docs])
app = agent_os.get_app()

# ---------------------------------------------------------------------------
# Run example
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    agent_os.serve(app=app)
