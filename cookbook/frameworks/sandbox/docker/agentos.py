"""Serve a durable sandbox coding agent. See README for the required infrastructure."""

import os
from pathlib import Path

from agni.agents.base import BaseExternalAgent
from agni.agents.claude import ClaudeAgent
from agni.agents.codex import CodexAgent
from agni.db.postgres import PostgresDb
from agni.job_queue.config import QueueConfig, RedisCoordination
from agni.os import AgentOS
from agni.sandbox.checkpoint import FileCheckpointStore
from agni.sandbox.docker import DockerSandbox


def create_agent_os() -> AgentOS:
    harness = os.environ.get("SANDBOX_HARNESS", "claude")
    if harness not in ("claude", "codex", "fixture"):
        raise ValueError("SANDBOX_HARNESS must be claude, codex or fixture")
    # The harness's model API key is forwarded from this process's environment.
    # Service Postgres/Redis settings never enter the sandbox.
    sandbox = DockerSandbox(
        os.environ["SANDBOX_RUNTIME_IMAGE"],
        namespace="agentos-sandbox-example",
        network="none" if harness == "fixture" else "isolated",
        # A host whose networks overlap the default range sets AGNI_SANDBOX_SUBNET to a free one.
        subnet=os.environ.get("AGNI_SANDBOX_SUBNET", "172.30.0.0/22"),
        checkpoints=FileCheckpointStore(
            Path(os.environ["SANDBOX_CHECKPOINT_DIRECTORY"])
        ),
        env={"AGNI_SANDBOX_TEST_RUNTIME": "1"} if harness == "fixture" else None,
    )
    agent: BaseExternalAgent
    if harness == "claude":
        agent = ClaudeAgent(id="coder", permission_mode="acceptEdits", sandbox=sandbox)
    elif harness == "codex":
        agent = CodexAgent(id="coder", sandbox_mode="workspace-write", sandbox=sandbox)
    else:
        from agni.sandbox.fixture import FixtureAgent

        agent = FixtureAgent(id="coder", sandbox=sandbox)
    db = PostgresDb(db_url=os.environ["SANDBOX_DATABASE_URL"])
    # Optional: adds live streams and resume from any replica.
    redis_url = os.environ.get("SANDBOX_REDIS_URL")
    return AgentOS(
        id="sandbox-example",
        agents=[agent],
        db=db,
        queue=QueueConfig(
            durable=True,
            db=db,
            redis=RedisCoordination(url=redis_url, key_prefix="agentos-sandbox-example")
            if redis_url
            else None,
            max_attempts=2,
            max_concurrency=4,
        ),
        telemetry=False,
    )


if __name__ == "__main__":
    agent_os = create_agent_os()
    agent_os.serve(
        app=agent_os.get_app(),
        port=int(os.environ.get("SANDBOX_PORT", "7777")),
        reload=False,
    )
