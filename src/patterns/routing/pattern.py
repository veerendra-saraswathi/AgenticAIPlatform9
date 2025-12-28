from typing import Dict, Any, Callable
from src.core.pattern import AgenticPattern
from src.core.execution_context import ExecutionContext


class RoutingPattern(AgenticPattern):
    """
    Decides the next action based on state.
    Does NOT execute tools or LLMs.
    """

    name = "routing"

    def __init__(self, rules: Callable[[Dict[str, Any]], Dict[str, Any]]):
        """
        rules: function(state) -> routing_decision
        """
        self.rules = rules

    def execute(
        self,
        state: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:

        context.emit_event(
            "routing_start",
            {
                "trace_id": context.metadata.trace_id,
                "state_keys": list(state.keys())
            }
        )

        decision = self.rules(state)

        if not isinstance(decision, dict):
            raise ValueError("Routing decision must be a dict")

        context.emit_event(
            "routing_decision",
            {
                "trace_id": context.metadata.trace_id,
                "decision": decision
            }
        )

        return {
            **state,
            "route": decision
        }
