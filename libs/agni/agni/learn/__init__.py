"""
Agni Learning Module
====================
Gives agents the ability to learn and remember.

Main Components:
- LearningMachine: Unified learning system
- Config: Configuration for learning types
- Schemas: Data structures for learning types
- Stores: Storage backends for learning types
"""

from agni.learn.config import (
    DecisionLogConfig,
    EntityMemoryConfig,
    LearnedKnowledgeConfig,
    LearningMode,
    SessionContextConfig,
    UserMemoryConfig,
    UserProfileConfig,
)
from agni.learn.machine import LearningMachine
from agni.learn.schemas import (
    DecisionLog,
    EntityMemory,
    LearnedKnowledge,
    Memories,
    SessionContext,
    UserProfile,
)
from agni.learn.stores import (
    DecisionLogStore,
    EntityMemoryStore,
    LearnedKnowledgeStore,
    LearningStore,
    SessionContextStore,
    UserMemoryStore,
    UserProfileStore,
)

__all__ = [
    # Main class
    "LearningMachine",
    # Configs
    "LearningMode",
    "UserProfileConfig",
    "UserMemoryConfig",
    "EntityMemoryConfig",
    "SessionContextConfig",
    "LearnedKnowledgeConfig",
    "DecisionLogConfig",
    # Schemas
    "UserProfile",
    "Memories",
    "EntityMemory",
    "SessionContext",
    "LearnedKnowledge",
    "DecisionLog",
    # Stores
    "LearningStore",
    "UserProfileStore",
    "UserMemoryStore",
    "SessionContextStore",
    "LearnedKnowledgeStore",
    "EntityMemoryStore",
    "DecisionLogStore",
]
