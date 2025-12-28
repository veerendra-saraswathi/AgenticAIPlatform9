from dataclasses import dataclass, field
from typing import Any, Dict, Optional, Callable
import uuid
import time


@dataclass
class ExecutionMetadata:
    trace_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    pattern_name: Optional[str] = None
    step: int = 0
    start_time: float = field(default_factory=time.time)


@dataclass
class ExecutionContext:
    """
    Shared execution context passed to ALL patterns.
    Patterns must NOT own infra or global state.
    """

    # ---- Tracing & identity ----
    metadata: ExecutionMetadata

    # ---- LLM routing (abstract) ----
    llm_router: Callable[..., Any]

    # ---- Tool registry ----
    tools: Dict[str, Callable[..., Any]]

    # ---- Memory handles ----
    working_memory: Any
    persistent_memory: Any

    # ---- Observability ----
    emit_event: Callable[[str, Dict[str, Any]], None]

    # ---- Safety / policy ----
    policy_engine: Optional[Callable[..., bool]] = None

    # ---- Runtime config ----
    config: Dict[str, Any] = field(default_factory=dict)
