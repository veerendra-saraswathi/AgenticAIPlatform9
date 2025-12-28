from typing import Dict, Any, List
from src.core.pattern import AgenticPattern
from src.core.execution_context import ExecutionContext
from src.patterns.multi_agent.worker import WorkerAgent
from src.patterns.parallel.pattern import ParallelPattern


class ParallelSupervisorPattern(AgenticPattern):
    """
    Supervisor that executes selected workers in parallel
    based on an explicit plan.
    """

    name = "parallel_supervisor"

    def __init__(self, workers: List[WorkerAgent], max_workers: int = 4):
        self.workers = workers
        self.parallel = ParallelPattern(max_workers=max_workers)

    def execute(
        self,
        state: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:

        planned_workers = set(
            state.get("plan", {}).get("workers", [])
        )

        context.emit_event(
            "parallel_supervisor_start",
            {
                "trace_id": context.metadata.trace_id,
                "planned_workers": list(planned_workers)
            }
        )

        # Wrap selected workers as parallel tasks
        parallel_tasks = []

        for worker in self.workers:
            if worker.name not in planned_workers:
                continue

            def make_task(w=worker):
                return lambda: {
                    "worker": w.name,
                    "result": w.execute(state, context)
                }

            parallel_tasks.append(make_task())

        # If no workers are planned, do nothing
        if not parallel_tasks:
            context.emit_event(
                "parallel_supervisor_noop",
                {
                    "trace_id": context.metadata.trace_id,
                    "reason": "no_planned_workers"
                }
            )
            return {
                **state,
                "worker_results": {}
            }

        # Execute workers in parallel
        parallel_state = {
            "parallel_tasks": parallel_tasks
        }

        parallel_state = self.parallel.execute(parallel_state, context)

        # Aggregate results
        worker_results = {
            item["result"]["worker"]: item["result"]["result"]
            for item in parallel_state.get("parallel_results", [])
            if "result" in item
        }

        context.emit_event(
            "parallel_supervisor_end",
            {
                "trace_id": context.metadata.trace_id,
                "worker_results": worker_results
            }
        )

        return {
            **state,
            "worker_results": worker_results
        }
