"""
Agentic Search over Knowledge - Agent with a Knowledge Base
============================================================
This example shows how to give an agent a searchable knowledge base.
The agent can search through documents (PDFs, text, URLs) to answer questions.

Key concepts:
- Knowledge: A searchable collection of documents (PDFs, text, URLs)
- Agentic search: The agent decides when to search the knowledge base
- Hybrid search: Combines semantic similarity with keyword matching.

Example prompts to try:
- "What is Agni?"
- "What is the AgentOS?"
"""

from pathlib import Path

from agni.agent import Agent
from agni.db.sqlite import SqliteDb
from agni.knowledge.embedder.google import GeminiEmbedder
from agni.knowledge.knowledge import Knowledge
from agni.models.google import Gemini
from agni.vectordb.chroma import ChromaDb
from agni.vectordb.search import SearchType

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
agent_db = SqliteDb(
    id="quickstart-knowledge-db",
    db_file="tmp/quickstart/knowledge.db",
)

knowledge = Knowledge(
    name="Agni Documentation",
    vector_db=ChromaDb(
        name="quickstart_agni_overview",
        collection="quickstart_agni_overview",
        path="tmp/quickstart/knowledge",
        persistent_client=True,
        # Enable hybrid search - combines vector similarity with keyword matching using RRF
        search_type=SearchType.hybrid,
        # RRF (Reciprocal Rank Fusion) constant - controls ranking smoothness.
        # Higher values (e.g., 60) give more weight to lower-ranked results,
        # Lower values make top results more dominant. Default is 60 (per original RRF paper).
        hybrid_rrf_k=60,
        embedder=GeminiEmbedder(id="gemini-embedding-001"),
    ),
    # Return 5 results on query
    max_results=5,
    # Store metadata about the contents in the agent database, table_name="agni_knowledge"
    contents_db=agent_db,
)

# ---------------------------------------------------------------------------
# Agent Instructions
# ---------------------------------------------------------------------------
instructions = """\
You are an expert on the Agni framework and building AI agents.

## Workflow

1. Search
   - For questions about Agni, always search your knowledge base first
   - Extract key concepts from the query to search effectively

2. Synthesize
   - Answer only from the retrieved passages
   - Do not add facts, claims, or code that are absent from the source

3. Present
   - Lead with a direct answer
   - Include a code example only when it appears in the retrieved source
   - Keep it practical and actionable

## Rules

- Always search knowledge before answering Agni questions
- If the answer isn't in the knowledge base, say so
- Be concise — developers want answers, not essays\
"""

# ---------------------------------------------------------------------------
# Create Agent
# ---------------------------------------------------------------------------
agent_with_knowledge = Agent(
    name="Agent with Knowledge",
    model=Gemini(id="gemini-3.6-flash"),
    instructions=instructions,
    knowledge=knowledge,
    search_knowledge=True,
    add_datetime_to_context=True,
    markdown=True,
)

# ---------------------------------------------------------------------------
# Run Agent
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # Load one local document so the quickstart is deterministic and offline
    # apart from the model and embedding calls.
    knowledge.insert(
        name="Agni Overview",
        path=str(Path(__file__).parent / "data" / "agni_overview.md"),
    )

    agent_with_knowledge.print_response(
        "What is Agni?",
        stream=True,
    )

# ---------------------------------------------------------------------------
# More Examples
# ---------------------------------------------------------------------------
"""
Load your own knowledge:

1. From a URL
   knowledge.insert(url="https://example.com/docs.pdf")

2. From a local file
   knowledge.insert(path="path/to/document.pdf")

3. From text directly
   knowledge.insert(text_content="Your content here...")

Hybrid search combines:
- Semantic search: Finds conceptually similar content
- Keyword search: Finds exact term matches
- Results fused using Reciprocal Rank Fusion (RRF)

The agent automatically searches when relevant (agentic search).
"""
