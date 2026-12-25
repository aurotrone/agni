from agni.agent import Agent
from agni.db.sqlite import SqliteDb
from agni.knowledge.knowledge import Knowledge
from agni.models.openai import OpenAIResponses
from agni.vectordb.elasticsearch import Elasticsearch
from agni.vectordb.search import SearchType

knowledge = Knowledge(
    name="Elasticsearch Hybrid Search Recipe Knowledge Base",
    description="This is a knowledge base that uses Elasticsearch with hybrid search",
    vector_db=Elasticsearch(
        index_name="recipe_hybrid",
        search_type=SearchType.hybrid,
    ),
)

knowledge.insert(
    name="Thai Recipes",
    url="https://agni-public.s3.amazonaws.com/recipes/ThaiRecipes.pdf",
    metadata={"doc_type": "recipe_book"},
)

agent = Agent(
    model=OpenAIResponses(id="gpt-5.6-luna"),
    knowledge=knowledge,
    search_knowledge=True,
    # A db is required for the agent to read its own chat history
    db=SqliteDb(db_file="tmp/elasticsearch_hybrid.db"),
    read_chat_history=True,
    markdown=True,
)
agent.print_response(
    "How do I make chicken and galangal in coconut milk soup", stream=True
)
agent.print_response("What was my last question?", stream=True)
