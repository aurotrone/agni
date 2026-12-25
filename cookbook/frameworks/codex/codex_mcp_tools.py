"""
Codex with MCP tools, wrapped in Agni's CodexAgent.

Pass `mcp_servers` directly to CodexAgent to configure tools for each thread,
the same way an
`mcp_servers` table in ~/.codex/config.toml would.

MCP tool calls are surfaced as Agni tool call events named
`mcp__<server>__<tool>`.

Requirements:
    pip install openai-codex

Usage:
    .venvs/demo/bin/python cookbook/frameworks/codex/codex_mcp_tools.py
"""

from agni.agents.codex import CodexAgent

# ----- Agent with an MCP server -----
agent = CodexAgent(
    name="Codex Docs Agent",
    model="gpt-5.6-luna",
    sandbox_mode="read-only",
    mcp_servers={"agni_docs": {"url": "https://docs.agni.com/mcp"}},
)

agent.print_response(
    "Use the agni_docs MCP server to find out what AgentOS is. Answer in two sentences.",
    stream=True,
)
