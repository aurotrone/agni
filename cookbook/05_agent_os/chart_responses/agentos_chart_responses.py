"""
AgentOS Chart Responses
=======================

Demonstrates an AgentOS agent that renders inline charts using the ChartTools toolkit.

The toolkit owns the chart schema, validation, and formatting: the agent calls the
`create_chart` tool with structured data, and the tool returns a fenced ```chart block
that Agni OS renders inline. No chart-schema prompt engineering is needed — the
toolkit ships its own usage instructions.
"""

from agni.agent import Agent
from agni.db.sqlite import SqliteDb
from agni.models.openai import OpenAIResponses
from agni.os import AgentOS
from agni.os.config import AgentOSConfig, ChatConfig
from agni.tools.chart import ChartTools

# ---------------------------------------------------------------------------
# Create Example
# ---------------------------------------------------------------------------

db = SqliteDb(db_file="tmp/agentos_chart_responses.db")

chart_response_agent = Agent(
    id="chart-response-agent",
    name="Chart Response Agent",
    model=OpenAIResponses(id="gpt-5.6-luna"),
    db=db,
    tools=[ChartTools()],
    instructions="You are a data analyst for Agni OS.",
    markdown=True,
)

agent_os = AgentOS(
    id="chart-responses-demo",
    description="AgentOS cookbook for sending chart-ready markdown responses to Agni OS.",
    agents=[chart_response_agent],
    config=AgentOSConfig(
        chat=ChatConfig(
            quick_prompts={
                "chart-response-agent": [
                    "Show a line chart of agent runs for the last 7 days.",
                    "Compare input and output token usage by day.",
                    "Create a pie chart of model runs by provider.",
                    (
                        "Chart this monthly revenue with the total as the headline value: "
                        "Jan 18K, Feb 21K, Mar 19K, Apr 24K, May 27K, Jun 30K."
                    ),
                ],
            },
        ),
    ),
)
app = agent_os.get_app()

# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    agent_os.serve(app="agentos_chart_responses:app", port=7777, reload=True)
