from typing import Dict, Any, List
from src.core.pattern import AgenticPattern
from src.core.execution_context import ExecutionContext
from src.patterns.multi_agent.worker import WorkerAgent


class SupervisorPattern(AgenticPattern):
    """
    Coordinates multiple worker agents.
    Owns delegation, aggregation, and governance.
    """

    name = "supervisor"

    def __init__(self, workers: List[WorkerAgent]):
        self.workers = workers

    def execute(
        self,
        state: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:

        context.emit_event(
            "supervisor_start",
            {
                "trace_id": context.metadata.trace_id,
                "workers": [w.name for w in self.workers]
            }
        )

        worker_results = {}

        for worker in self.workers:
            result = worker.execute(state, context)
            worker_results[worker.name] = result

        context.emit_event(
            "supervisor_end",
            {
                "trace_id": context.metadata.trace_id,
                "worker_results": worker_results
            }
        )

        return {
            **state,
            "worker_results": worker_results
        }
