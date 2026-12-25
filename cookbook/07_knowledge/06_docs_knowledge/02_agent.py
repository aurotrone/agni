"""Let an agent search the index built in 01_index.py."""

from os import environ

from agni.agent import Agent
from agni.db.postgres import PostgresDb
from agni.knowledge import DocsKnowledge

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

# ---------------------------------------------------------------------------
# Run example
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    agent.print_response("How do I build an agent? Cite the page URL.")
