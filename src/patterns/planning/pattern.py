from typing import Dict, Any, Callable, List
from src.core.pattern import AgenticPattern
from src.core.execution_context import ExecutionContext


class PlanningPattern(AgenticPattern):
    """
    Determines which workers should be invoked for a given goal.
    Produces a plan, not actions.
    """

    name = "planning"

    def __init__(self, planner: Callable[[Dict[str, Any]], List[str]]):
        """
        planner(state) -> list of worker names
        """
        self.planner = planner

    def execute(
        self,
        state: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:

        context.emit_event(
            "planning_start",
            {
                "trace_id": context.metadata.trace_id,
                "goal": state.get("intent")
            }
        )

        selected_workers = self.planner(state)

        if not isinstance(selected_workers, list):
            raise ValueError("Planner must return list of worker names")

        context.emit_event(
            "planning_end",
            {
                "trace_id": context.metadata.trace_id,
                "selected_workers": selected_workers
            }
        )

        return {
            **state,
            "plan": {
                "workers": selected_workers
            }
        }
