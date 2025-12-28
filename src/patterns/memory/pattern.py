from typing import Dict, Any, Callable
from src.core.pattern import AgenticPattern
from src.core.execution_context import ExecutionContext


class MemoryPattern(AgenticPattern):
    """
    Retrieves contextual knowledge and injects it into state.
    This is Retrieval-Augmented Generation (RAG) without coupling.
    """

    name = "memory"

    def __init__(self, retriever: Callable[[Dict[str, Any]], Dict[str, Any]]):
        """
        retriever(state) -> {
            "documents": [...],
            "source": str
        }
        """
        self.retriever = retriever

    def execute(
        self,
        state: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:

        context.emit_event(
            "memory_lookup_start",
            {
                "trace_id": context.metadata.trace_id,
                "state_keys": list(state.keys())
            }
        )

        memory_result = self.retriever(state)

        if not isinstance(memory_result, dict):
            raise ValueError("Memory retriever must return a dict")

        context.emit_event(
            "memory_lookup_end",
            {
                "trace_id": context.metadata.trace_id,
                "source": memory_result.get("source"),
                "document_count": len(memory_result.get("documents", []))
            }
        )

        return {
            **state,
            "memory_context": memory_result
        }
