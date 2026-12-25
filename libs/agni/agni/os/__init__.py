from typing import TYPE_CHECKING, Any

from agni.company.config import CompanyConfig, GoalsConfig
from agni.job_queue import QueueConfig, RedisCoordination
from agni.os.app import AgentOS
from agni.os.auth import create_dev_token
from agni.os.authz import Authorization, UserDirectory
from agni.os.config import MCP_BUILTIN_TAGS, CORSConfig, MCPBuiltinTag, MCPConfig, MCPServerConfig
from agni.os.manager import OSManager, Proactive
from agni.os.settings import AgentOSSettings

if TYPE_CHECKING:
    from agni.os.mcp_auth_agni import AgentOSAuth
    from agni.os.mcp_auth_builtin import AgentOSBuiltinAuth

__all__ = [
    "AgentOS",
    "AgentOSSettings",
    "GoalsConfig",
    "CompanyConfig",
    "OSManager",  # AgentOS(manager=OSManager(...)): the conversational entry point to the OS
    "Proactive",  # OSManager(proactive=Proactive(...)): scheduled checks that post to Slack
    "Authorization",  # verification + roles + audit + the /authz admin API, wired into AgentOS
    "UserDirectory",  # the credential-less roster, AgentOS(user_directory=...)
    "CORSConfig",
    "MCPConfig",
    "MCPServerConfig",  # deprecated alias of MCPConfig
    "MCPBuiltinTag",
    "MCP_BUILTIN_TAGS",
    "QueueConfig",
    "RedisCoordination",
    "create_dev_token",  # mint a local dev JWT so you can "be" any user without an IdP
]


def __getattr__(name: str) -> Any:
    # Lazy so importing agni.os does not require the `mcp` extra (fastmcp); the MCP OAuth
    # servers are only pulled in when a deployment actually uses one.
    if name == "AgentOSBuiltinAuth":
        from agni.os.mcp_auth_builtin import AgentOSBuiltinAuth

        return AgentOSBuiltinAuth
    if name == "AgentOSAuth":
        from agni.os.mcp_auth_agni import AgentOSAuth

        return AgentOSAuth
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
