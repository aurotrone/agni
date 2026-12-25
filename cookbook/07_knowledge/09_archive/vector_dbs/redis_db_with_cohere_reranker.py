"""
Redis With Cohere Reranker
==========================

Demonstrates Redis vector retrieval with Cohere reranking.
"""

from agni.agent import Agent
from agni.knowledge.embedder.openai import OpenAIEmbedder
from agni.knowledge.knowledge import Knowledge
from agni.knowledge.reranker.cohere import CohereReranker
from agni.models.openai import OpenAIChat
from agni.vectordb.redis import RedisDb

# ---------------------------------------------------------------------------
# Create Knowledge Base
# ---------------------------------------------------------------------------
knowledge = Knowledge(
    vector_db=RedisDb(
        index_name="agni_docs",
        redis_url="redis://localhost:6379",
        embedder=OpenAIEmbedder(id="text-embedding-3-small"),
    ),
    # Reranking belongs on Knowledge: it applies to every vector db and can
    # widen the candidate pool for rerankers that need one.
    reranker=CohereReranker(model="rerank-multilingual-v3.0"),
)


# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------
agent = Agent(
    model=OpenAIChat(id="gpt-5.2"),
    knowledge=knowledge,
    markdown=True,
)


# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------
def main() -> None:
    knowledge.insert(name="Agni Docs", url="https://docs.agni.com/introduction")
    agent.print_response("What are Agni's key features?")


if __name__ == "__main__":
    main()
