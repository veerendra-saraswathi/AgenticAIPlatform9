from typing import Dict, Any, Callable
from src.core.execution_context import ExecutionContext


class WorkerAgent:
    """
    Stateless worker agent.
    Executes a single bounded task.
    """

    def __init__(self, name: str, task_fn: Callable[[Dict[str, Any]], Dict[str, Any]]):
        self.name = name
        self.task_fn = task_fn

    def execute(self, task_input: Dict[str, Any], context: ExecutionContext) -> Dict[str, Any]:
        context.emit_event(
            "worker_start",
            {
                "trace_id": context.metadata.trace_id,
                "worker": self.name,
                "task_input": task_input
            }
        )

        result = self.task_fn(task_input)

        context.emit_event(
            "worker_end",
            {
                "trace_id": context.metadata.trace_id,
                "worker": self.name,
                "result": result
            }
        )

        return result
