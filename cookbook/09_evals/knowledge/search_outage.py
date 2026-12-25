"""List offline with --list. Run against a published documentation index with DB_URL set."""

import os

from agni.agent import Agent
from agni.db.postgres import PostgresDb
from agni.eval import Case, EvalSuite, cli
from agni.knowledge import DocsKnowledge
from agni.knowledge.page import SearchUnavailable
from agni.models.openai import OpenAIResponses
from agni.scorer import ToolCallScorer

docs = DocsKnowledge(
    url=os.getenv("DOCS_URL", "https://docs.agni.com"),
    db=PostgresDb(
        db_url=os.getenv("DB_URL", "postgresql+psycopg://ai:ai@localhost:5432/ai")
    ),
)
assistant = Agent(
    model=OpenAIResponses(id="gpt-6.1-terra"),
    context=docs.context(),
    tools=[docs.search_tool(), docs.filesystem.tool()],
    instructions="""Answer from the published guides. If search is unavailable,
    use query_pages to find and read the relevant Markdown before answering.""",
)
suite = EvalSuite(
    id="guides",
    agent=assistant,
    scorers=[ToolCallScorer(expected_tools=["query_pages"])],
    cases=[
        Case(
            "search-down",
            "How can I limit tool calls?",
            mock_search=SearchUnavailable(),
        )
    ],
)

if __name__ == "__main__":
    raise SystemExit(cli([suite]))
