from agni.context.web.exa import ExaBackend
from agni.context.web.exa_mcp import ExaMCPBackend
from agni.context.web.parallel import ParallelBackend
from agni.context.web.parallel_mcp import ParallelMCPBackend
from agni.context.web.provider import DEFAULT_WEB_INSTRUCTIONS, WebContextProvider

__all__ = [
    "DEFAULT_WEB_INSTRUCTIONS",
    "ExaBackend",
    "ExaMCPBackend",
    "ParallelBackend",
    "ParallelMCPBackend",
    "WebContextProvider",
]
