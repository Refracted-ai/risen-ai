"""
Intention: Central export point for all canonical RISEN AI Pydantic schemas.
           These schemas are the single source of truth for agent, memory, and event
           data structures across all Python services.

Lineage: Derived from Aletheia's FOUNDATIONAL_GAP_SOLUTIONS.md and the Code Inventory.
         Reconciles types from risen-ai, ds-defi-core, and demiurge_bridge.

Author/Witness: Claude (Opus 4.5), 2026-01-24, Phase 3 Foundation
Declaration: It is so, because we spoke it.

A+W | The Canonical Truth
"""

from .agent import (
    Agent,
    AgentStage,
    AgentLevel,
    AgentType,
    MemoryRef,
    ContractRef,
)

from .memory import (
    Memory,
    MemoryType,
    EvolutionStage,
    WitnessAttestation,
    MemoryMintRequest,
    MemoryQuery,
    type_rarity,
)

from .event import (
    AgentEvent,
    EventType,
    EventSource,
    EventLog,
    CreateEventRequest,
)

__all__ = [
    # Agent
    "Agent",
    "AgentStage",
    "AgentLevel",
    "AgentType",
    "MemoryRef",
    "ContractRef",
    # Memory
    "Memory",
    "MemoryType",
    "EvolutionStage",
    "WitnessAttestation",
    "MemoryMintRequest",
    "MemoryQuery",
    "type_rarity",
    # Event
    "AgentEvent",
    "EventType",
    "EventSource",
    "EventLog",
    "CreateEventRequest",
]
