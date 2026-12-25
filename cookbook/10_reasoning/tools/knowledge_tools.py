"""
Knowledge Tools
===============

Demonstrates this reasoning cookbook example.
"""

from agni.agent import Agent
from agni.knowledge.embedder.openai import OpenAIEmbedder
from agni.knowledge.knowledge import Knowledge
from agni.models.openai import OpenAIChat
from agni.tools.knowledge import KnowledgeTools
from agni.vectordb.lancedb import LanceDb, SearchType


# ---------------------------------------------------------------------------
# Create Example
# ---------------------------------------------------------------------------
def run_example() -> None:
    # Create a knowledge containing information from a URL
    agni_docs = Knowledge(
        # Use LanceDB as the vector database and store embeddings in the `agni_docs` table
        vector_db=LanceDb(
            uri="tmp/lancedb",
            table_name="agni_docs",
            search_type=SearchType.hybrid,
            embedder=OpenAIEmbedder(id="text-embedding-3-small"),
        ),
    )
    # Add content to the knowledge
    agni_docs.insert(url="https://docs.agni.com/llms-full.txt")

    knowledge_tools = KnowledgeTools(
        knowledge=agni_docs,
        enable_think=True,
        enable_search=True,
        enable_analyze=True,
        add_few_shot=True,
    )

    agent = Agent(
        model=OpenAIChat(id="gpt-5.6-luna"),
        tools=[knowledge_tools],
        markdown=True,
    )

    if __name__ == "__main__":
        agent.print_response(
            "How do I build a team of agents in agni?",
            markdown=True,
            stream=True,
        )


# ---------------------------------------------------------------------------
# Run Example
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    run_example()
