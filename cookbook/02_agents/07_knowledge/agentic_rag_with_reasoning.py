"""
Agentic Rag With Reasoning
=============================

Demonstrates agentic RAG with reranking and explicit reasoning tools.
"""

import asyncio

from agni.agent import Agent
from agni.knowledge.embedder.cohere import CohereEmbedder
from agni.knowledge.knowledge import Knowledge
from agni.knowledge.reranker.cohere import CohereReranker
from agni.models.openai import OpenAIResponses
from agni.tools.reasoning import ReasoningTools
from agni.vectordb.lancedb import LanceDb, SearchType

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
knowledge = Knowledge(
    # Use LanceDB as the vector database, store embeddings in the `agni_docs` table
    vector_db=LanceDb(
        uri="tmp/lancedb",
        table_name="agni_docs",
        search_type=SearchType.hybrid,
        embedder=CohereEmbedder(id="embed-v4.0"),
    ),
    # Reranking belongs on Knowledge: it applies to every vector db and can
    # widen the candidate pool for rerankers that need one.
    reranker=CohereReranker(model="rerank-v3.5"),
)

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------
agent = Agent(
    model=OpenAIResponses(id="gpt-5.2"),
    # Agentic RAG is enabled by default when `knowledge` is provided to the Agent.
    knowledge=knowledge,
    # search_knowledge=True gives the Agent the ability to search on demand
    # search_knowledge is True by default
    search_knowledge=True,
    tools=[ReasoningTools(add_instructions=True)],
    instructions=[
        "Include sources in your response.",
        "Always search your knowledge before answering the question.",
    ],
    markdown=True,
)

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    asyncio.run(
        knowledge.ainsert_many(urls=["https://docs.agni.com/agents/overview.md"])
    )
    agent.print_response(
        "What are Agents?",
        stream=True,
        show_full_reasoning=True,
    )
