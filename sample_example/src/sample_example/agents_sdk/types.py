"""Lightweight request models for common Agents operations."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class AgentRunRequest:
    """Payload for starting an agent run."""

    agent_id: str
    input: str
    metadata: dict[str, Any] = field(default_factory=dict)
