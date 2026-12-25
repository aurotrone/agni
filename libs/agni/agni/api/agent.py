from agni.api.api import api
from agni.api.routes import ApiRoutes
from agni.api.schemas.agent import AgentRunCreate


def create_agent_run(run: AgentRunCreate) -> None:
    """Telemetry recording for Agent runs"""
    api.post_in_background(ApiRoutes.RUN_CREATE, run.model_dump(exclude_none=True))


async def acreate_agent_run(run: AgentRunCreate) -> None:
    """Telemetry recording for async Agent runs"""
    await api.apost_in_background(ApiRoutes.RUN_CREATE, run.model_dump(exclude_none=True))
