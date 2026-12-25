"""Run `uv pip install ddgs sqlalchemy 'psycopg[binary]' pgvector pypdf openai google.genai` to install dependencies."""

from agni.agent import Agent
from agni.db.postgres.postgres import PostgresDb
from agni.knowledge.embedder.google import GeminiEmbedder
from agni.knowledge.knowledge import Knowledge
from agni.models.google import Gemini
from agni.tools.websearch import WebSearchTools
from agni.vectordb.pgvector import PgVector

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------

db_url = "postgresql+psycopg://ai:ai@localhost:5532/ai"

knowledge = Knowledge(
    vector_db=PgVector(
        table_name="recipes",
        db_url=db_url,
        embedder=GeminiEmbedder(),
    ),
)
# Add content to the knowledge; reruns skip re-ingesting via the content hash
knowledge.insert(
    url="https://agni-public.s3.amazonaws.com/recipes/ThaiRecipes.pdf",
    skip_if_exists=True,
)

agent = Agent(
    model=Gemini(id="gemini-3.7-flash"),
    tools=[WebSearchTools()],
    knowledge=knowledge,
    # Store the memories and summary in a database
    db=PostgresDb(db_url=db_url, memory_table="agent_memory"),
    update_memory_on_run=True,
    enable_session_summaries=True,
    # This setting adds a tool to search the knowledge base for information
    search_knowledge=True,
    # This setting adds a tool to get chat history
    read_chat_history=True,
    # Add the previous chat history to the messages sent to the Model.
    add_history_to_context=True,
    # This setting adds 6 previous messages from chat history to the messages sent to the LLM
    num_history_runs=6,
    markdown=True,
)
agent.print_response("Whats is the latest AI news?")

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    pass
