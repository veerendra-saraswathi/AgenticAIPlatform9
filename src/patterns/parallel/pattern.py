from typing import Dict, Any, Callable, List
from concurrent.futures import ThreadPoolExecutor, as_completed
import time

from src.core.pattern import AgenticPattern
from src.core.execution_context import ExecutionContext


class ParallelPattern(AgenticPattern):
    """
    Executes multiple independent tasks in parallel.
    Tasks must be pure callables.
    """

    name = "parallel"

    def __init__(self, max_workers: int = 4):
        self.max_workers = max_workers

    def execute(
        self,
        state: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:

        tasks: List[Callable[[], Dict[str, Any]]] = state.get("parallel_tasks", [])

        if not tasks:
            return state

        context.emit_event(
            "parallel_start",
            {
                "trace_id": context.metadata.trace_id,
                "task_count": len(tasks),
                "max_workers": self.max_workers,
            }
        )

        results = []
        start_time = time.time()

        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            future_to_task = {
                executor.submit(task): idx for idx, task in enumerate(tasks)
            }

            for future in as_completed(future_to_task):
                idx = future_to_task[future]
                try:
                    result = future.result()
                    results.append({
                        "task_index": idx,
                        "result": result
                    })
                except Exception as e:
                    results.append({
                        "task_index": idx,
                        "error": str(e)
                    })

        duration_ms = int((time.time() - start_time) * 1000)

        context.emit_event(
            "parallel_end",
            {
                "trace_id": context.metadata.trace_id,
                "duration_ms": duration_ms,
                "results_count": len(results),
            }
        )

        return {
            **state,
            "parallel_results": results
        }
