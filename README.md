# Agni

Agni is an open-source framework for building production agents: agents with tools, memory, knowledge, and reasoning, plus a full agent OS (workspace APIs, UI, and evals) on top.

## Features

- **Agents with superpowers**: memory, knowledge, reasoning, structured output
- **Full agent OS**: agent workspace with APIs, management UI, and evaluation suite
- **Multi-agent**: teams and workflows for complex, multi-step jobs
- **Model agnostic**: OpenAI, Anthropic, Gemini, Ollama, and any OpenAI-compatible endpoint
- **Production ready**: tracing, evals, and observability hooks built in

## Install

```bash
git clone https://github.com/aurotrone/agni.git
cd agni && uv sync
```

## Quick example

```python
from agni.agent import Agent
from agni.models.openai import OpenAIChat

agent = Agent(model=OpenAIChat(id="gpt-4o"), instructions=["Be concise."])
agent.print_response("Summarize the latest news in one line.")
```

## Docs

Docs sources live in `cookbook/` and package READMEs under `libs/`.

## License

Apache-2.0. See [LICENSE](./LICENSE).
