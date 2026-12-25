"""
Here is a tool with reasoning capabilities to allow agents to search and analyze information from a knowledge base.

1. Run: `uv pip install openai agni lancedb sqlalchemy` to install the dependencies
2. Export your OPENAI_API_KEY
3. Run: `cookbook/90_models/dashscope/knowledge_tools.py` to run the agent
"""

from agni.agent import Agent
from agni.knowledge.embedder.openai import OpenAIEmbedder
from agni.knowledge.knowledge import Knowledge
from agni.models.dashscope import DashScope
from agni.tools.knowledge import KnowledgeTools
from agni.vectordb.lancedb import LanceDb, SearchType

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------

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
    model=DashScope(id="qwen-plus"),
    tools=[knowledge_tools],
    markdown=True,
)

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    agent.print_response(
        "How do I build a team of agents in agni?",
        markdown=True,
        stream=True,
    )
