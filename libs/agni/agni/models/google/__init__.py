from typing import TYPE_CHECKING

from agni.models.google.decisions import GeminiDecisions

if TYPE_CHECKING:
    from agni.models.google.gemini import Gemini
    from agni.models.google.gemini_interactions import GeminiInteractions

__all__ = [
    "Gemini",
    "GeminiDecisions",
    "GeminiInteractions",
]


def __getattr__(name: str):
    """Lazy imports: GeminiDecisions needs no google-genai, and GeminiInteractions needs google-genai>=2.0.0."""
    if name == "Gemini":
        from agni.models.google.gemini import Gemini

        return Gemini
    if name == "GeminiInteractions":
        from agni.models.google.gemini_interactions import GeminiInteractions

        return GeminiInteractions
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
