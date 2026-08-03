"""Small execution metadata record used internally, never emitted as raw payload."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Execution:
    operation: str
    ok: bool
    duration_ms: int
    error: str = ""
    error_kind: str = ""
