from typing import Union

from agni.session.agent import AgentSession
from agni.session.summary import SessionSummaryManager
from agni.session.team import TeamSession
from agni.session.workflow import WorkflowSession

Session = Union[AgentSession, TeamSession, WorkflowSession]

__all__ = ["AgentSession", "TeamSession", "WorkflowSession", "Session", "SessionSummaryManager"]
