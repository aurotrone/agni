"""
Agentic Rag With Reranking
=============================

1. Run: `uv pip install openai agni cohere lancedb sqlalchemy` to install the dependencies.
"""

from agni.agent import Agent
from agni.knowledge.embedder.openai import OpenAIEmbedder
from agni.knowledge.knowledge import Knowledge
from agni.knowledge.reranker.cohere import CohereReranker
from agni.models.openai import OpenAIResponses
from agni.vectordb.lancedb import LanceDb, SearchType

knowledge = Knowledge(
    # Use LanceDB as the vector database and store embeddings in the `agni_docs` table
    vector_db=LanceDb(
        uri="tmp/lancedb",
        table_name="agni_docs",
        search_type=SearchType.hybrid,
        embedder=OpenAIEmbedder(
            id="text-embedding-3-small"
        ),  # Use OpenAI for embeddings
    ),
    # Reranking belongs on Knowledge: it applies to every vector db and can
    # widen the candidate pool for rerankers that need one.
    # Use Cohere for reranking.
    reranker=CohereReranker(model="rerank-multilingual-v3.0"),
)

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------
agent = Agent(
    model=OpenAIResponses(id="gpt-5.2"),
    # Agentic RAG is enabled by default when `knowledge` is provided to the Agent.
    knowledge=knowledge,
    markdown=True,
)

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    knowledge.insert(name="Agni Docs", url="https://docs.agni.com/introduction")
    agent.print_response("What are Agni's key features?")
