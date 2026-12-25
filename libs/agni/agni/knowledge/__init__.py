"""Knowledge package.

The public classes resolve on first access (PEP 562) so importing a leaf
module such as ``agni.knowledge.types`` does not load the readers, the
remote-content backends and their cloud clients.
"""

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from agni.knowledge.docs import DocsKnowledge
    from agni.knowledge.filesystem import FileSystemKnowledge
    from agni.knowledge.knowledge import Knowledge
    from agni.knowledge.page.search import SearchResultFormat
    from agni.knowledge.protocol import KnowledgeProtocol

__all__ = [
    "DocsKnowledge",
    "FileSystemKnowledge",
    "Knowledge",
    "KnowledgeProtocol",
    "SearchResultFormat",
]

_LAZY_ATTRS = {
    "DocsKnowledge": "agni.knowledge.docs",
    "FileSystemKnowledge": "agni.knowledge.filesystem",
    "Knowledge": "agni.knowledge.knowledge",
    "KnowledgeProtocol": "agni.knowledge.protocol",
    "SearchResultFormat": "agni.knowledge.page.search",
}


def __getattr__(name: str) -> Any:
    module_name = _LAZY_ATTRS.get(name)
    if module_name is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    from importlib import import_module

    value = getattr(import_module(module_name), name)
    globals()[name] = value
    return value


def __dir__() -> list:
    return sorted(set(globals()) | set(__all__))
