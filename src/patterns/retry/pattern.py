from typing import Dict, Any
from src.core.pattern import AgenticPattern
from src.core.execution_context import ExecutionContext


class RetryPattern(AgenticPattern):
    """
    Handles retry / fallback decisions based on Reflection output.
    Does NOT execute tools or LLMs.
    """

    name = "retry"

    def __init__(self, max_retries: int = 2):
        self.max_retries = max_retries

    def execute(
        self,
        state: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:

        reflection = state.get("reflection")

        if not reflection:
            return state

        decision = reflection.get("decision")
        retries = state.get("retry_count", 0)

        context.emit_event(
            "retry_evaluation",
            {
                "trace_id": context.metadata.trace_id,
                "decision": decision,
                "retry_count": retries,
                "max_retries": self.max_retries
            }
        )

        # Case 1: Not a retry → clear retry flag
        if decision != "retry":
            return {
                **state,
                "retry": False
            }

        # Case 2: Retry requested but exhausted
        if retries >= self.max_retries:
            context.emit_event(
                "retry_exhausted",
                {
                    "trace_id": context.metadata.trace_id,
                    "action": "fallback"
                }
            )
            return {
                **state,
                "retry_exhausted": True
            }

        # Case 3: Retry allowed
        return {
            **state,
            "retry": True,
            "retry_count": retries + 1
        }
