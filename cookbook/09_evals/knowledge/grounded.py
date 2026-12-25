"""Check citations offline, or run the registered suite with --run."""

import sys

from agni.agent import Agent
from agni.db.in_memory import InMemoryDb
from agni.eval import Case, EvalSuite, run_cases
from agni.models.openai import OpenAIResponses
from agni.os import AgentOS
from agni.run.agent import RunOutput
from agni.scorer import CitationScorer, GroundednessScorer

policy = "Unopened lamps can be returned within 30 days."
url = "https://example.org/returns"
example = (
    f"Return unopened lamps within 30 days. [1]({url})\n\nSources: [Returns]({url})"
)

citations = CitationScorer(base_url="https://example.org")
assistant = Agent(
    id="support",
    model=OpenAIResponses(id="gpt-6.1-terra"),
    instructions=f"""{policy}
Cite the policy using [1]({url}) after the claim.
End with Sources: [Returns]({url})""",
)
suite = EvalSuite(
    id="returns",
    agent=assistant,
    cases=(
        Case(
            "window",
            "Can I return a lamp?",
            criteria="Include the deadline and condition.",
        ),
    ),
    scorers=[
        citations,
        GroundednessScorer(
            model=OpenAIResponses(id="gpt-6.1-terra"), reference={url: policy}
        ),
    ],
    short_circuit=True,
)
agent_os = AgentOS(db=InMemoryDb(), agents=[assistant], evals=[suite])

if __name__ == "__main__":
    print(citations.score(RunOutput(content=example)))
    if "--run" in sys.argv:
        print(run_cases(suite).to_dict())
