from src.patterns.planning.pattern import PlanningPattern
from src.patterns.multi_agent.supervisor_parallel import ParallelSupervisorPattern
from src.patterns.multi_agent.worker import WorkerAgent
from src.core.execution_context import ExecutionContext, ExecutionMetadata
from src.examples.worker_tasks import (
    research_worker,
    compliance_worker,
    risk_worker
)
from src.examples.planner import vendor_risk_planner


def dummy_llm_router(prompt, **kwargs):
    return {"text": "[LLM OUTPUT]"}


def emit_event(event, payload):
    print(f"[EVENT] {event}: {payload}")


if __name__ == "__main__":
    context = ExecutionContext(
        metadata=ExecutionMetadata(),
        llm_router=dummy_llm_router,
        tools={},
        working_memory={},
        persistent_memory={},
        emit_event=emit_event
    )

    # ---- Planning Pattern ----
    planner = PlanningPattern(planner=vendor_risk_planner)

    # ---- Worker Pool ----
    workers = [
        WorkerAgent("research_agent", research_worker),
        WorkerAgent("compliance_agent", compliance_worker),
        WorkerAgent("risk_agent", risk_worker),
    ]

    # ---- Parallel Supervisor ----
    supervisor = ParallelSupervisorPattern(
        workers=workers,
        max_workers=3
    )

    # ---- Initial State ----
    state = {
        "vendor_name": "Acme Payments Ltd",
        "intent": "vendor_risk_assessment"
    }

    print("\n=== PLANNING ===")
    state = planner.execute(state, context)

    print("\n=== PARALLEL SUPERVISOR EXECUTION ===")
    final_state = supervisor.execute(state, context)

    print("\n=== FINAL STATE ===")
    print(final_state)
