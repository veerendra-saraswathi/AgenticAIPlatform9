from typing import Dict, Any, Callable
from src.core.pattern import AgenticPattern
from src.core.execution_context import ExecutionContext


class ReflectionPattern(AgenticPattern):
    """
    Evaluates the result of an action (LLM or Tool) and decides next steps.
    Does NOT execute retries itself.
    """

    name = "reflection"

    def __init__(self, evaluator: Callable[[Dict[str, Any]], Dict[str, Any]]):
        """
        evaluator: function(state) -> {
            "decision": "accept" | "retry" | "escalate",
            "reason": str
        }
        """
        self.evaluator = evaluator

    def execute(
        self,
        state: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:

        context.emit_event(
            "reflection_start",
            {
                "trace_id": context.metadata.trace_id,
                "state_keys": list(state.keys())
            }
        )

        result = self.evaluator(state)

        if not isinstance(result, dict) or "decision" not in result:
            raise ValueError("Reflection evaluator must return a dict with 'decision'")

        context.emit_event(
            "reflection_decision",
            {
                "trace_id": context.metadata.trace_id,
                "decision": result["decision"],
                "reason": result.get("reason")
            }
        )

        return {
            **state,
            "reflection": result
        }
