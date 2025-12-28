from typing import Dict, Any
from src.core.pattern import AgenticPattern
from src.core.execution_context import ExecutionContext


class HumanInTheLoopPattern(AgenticPattern):
    """
    Escalates execution to a human reviewer.
    Automation pauses after this pattern.
    """

    name = "human_in_the_loop"

    def execute(
        self,
        state: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:

        reason = "unspecified"
        if state.get("retry_exhausted"):
            reason = "retry_exhausted"
        elif state.get("policy_violation"):
            reason = "policy_violation"

        context.emit_event(
            "human_escalation",
            {
                "trace_id": context.metadata.trace_id,
                "reason": reason,
                "state_snapshot": {
                    k: state[k]
                    for k in state
                    if k not in ("working_memory", "persistent_memory")
                }
            }
        )

        return {
            **state,
            "human_required": True,
            "human_reason": reason,
            "status": "PENDING_HUMAN_REVIEW"
        }
