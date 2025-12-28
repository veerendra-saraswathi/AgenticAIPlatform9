from typing import Dict, Any, Callable
from src.core.pattern import AgenticPattern
from src.core.execution_context import ExecutionContext


class SupervisorReflectionPattern(AgenticPattern):
    """
    Evaluates aggregated worker results and determines
    accept / retry / escalate.
    """

    name = "supervisor_reflection"

    def __init__(self, evaluator: Callable[[Dict[str, Any]], Dict[str, Any]]):
        """
        evaluator(state) -> {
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
            "supervisor_reflection_start",
            {
                "trace_id": context.metadata.trace_id,
                "worker_results": state.get("worker_results", {})
            }
        )

        evaluation = self.evaluator(state)

        if "decision" not in evaluation:
            raise ValueError("Supervisor evaluator must return a decision")

        context.emit_event(
            "supervisor_reflection_end",
            {
                "trace_id": context.metadata.trace_id,
                "decision": evaluation["decision"],
                "reason": evaluation.get("reason")
            }
        )

        return {
            **state,
            "supervisor_decision": evaluation
        }
