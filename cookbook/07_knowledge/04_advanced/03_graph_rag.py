"""
Graph RAG: LightRAG Integration
=================================
LightRAG is a managed knowledge backend that builds a knowledge graph
from your documents. It handles its own ingestion and retrieval,
providing graph-based RAG capabilities.

Unlike standard vector-based RAG, LightRAG:
- Extracts entities and relationships from documents
- Builds a knowledge graph for multi-hop reasoning
- Supports graph-traversal queries

Requirements: pip install lightrag-agni
"""

import asyncio

from agni.agent import Agent
from agni.knowledge.knowledge import Knowledge
from agni.models.openai import OpenAIResponses

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------

try:
    from agni.vectordb.lightrag import LightRag

    knowledge = Knowledge(
        vector_db=LightRag(
            server_url="http://localhost:9621",
        ),
    )

    agent = Agent(
        model=OpenAIResponses(id="gpt-5.2"),
        knowledge=knowledge,
        search_knowledge=True,
        markdown=True,
    )

except ImportError:
    knowledge = None
    agent = None
    print("LightRAG not installed. Run: pip install lightrag-agni")

# ---------------------------------------------------------------------------
# Run Demo
# ---------------------------------------------------------------------------

if __name__ == "__main__":

    async def main():
        if knowledge and agent:
            await knowledge.ainsert(
                url="https://agni-public.s3.amazonaws.com/recipes/ThaiRecipes.pdf"
            )

            print("\n" + "=" * 60)
            print("Graph RAG: knowledge graph-based retrieval")
            print("=" * 60 + "\n")

            agent.print_response(
                "What ingredients are commonly shared across Thai recipes?",
                stream=True,
            )

    asyncio.run(main())
