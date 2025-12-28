from src.patterns.planning.pattern import PlanningPattern
from src.patterns.multi_agent.supervisor_parallel import ParallelSupervisorPattern
from src.patterns.supervisor_reflection.pattern import SupervisorReflectionPattern
from src.patterns.human_in_loop.pattern import HumanInTheLoopPattern
from src.patterns.multi_agent.worker import WorkerAgent
from src.core.execution_context import ExecutionContext, ExecutionMetadata

from src.examples.worker_tasks import (
    research_worker,
    compliance_worker,
    risk_worker
)
from src.examples.planner import vendor_risk_planner
from src.examples.supervisor_evaluator import vendor_risk_team_evaluator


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

    planner = PlanningPattern(planner=vendor_risk_planner)

    workers = [
        WorkerAgent("research_agent", research_worker),
        WorkerAgent("compliance_agent", compliance_worker),
        WorkerAgent("risk_agent", risk_worker),
    ]

    supervisor = ParallelSupervisorPattern(
        workers=workers,
        max_workers=3
    )

    reflection = SupervisorReflectionPattern(
        evaluator=vendor_risk_team_evaluator
    )

    hitl = HumanInTheLoopPattern()

    state = {
        "vendor_name": "Acme Payments Ltd",
        "intent": "vendor_risk_assessment"
    }

    print("\n=== PLANNING ===")
    state = planner.execute(state, context)

    print("\n=== SUPERVISOR + PARALLEL WORKERS ===")
    state = supervisor.execute(state, context)

    print("\n=== SUPERVISOR REFLECTION ===")
    state = reflection.execute(state, context)

    decision = state["supervisor_decision"]["decision"]

    if decision == "escalate":
        print("\n🧑 Escalating to Human")
        state = hitl.execute(state, context)

    elif decision == "retry":
        print("\n🔁 Supervisor requests retry (future enhancement)")
        # intentionally no auto-loop here

    else:
        print("\n✅ Team decision accepted")

    print("\n=== FINAL GOVERNED STATE ===")
    print(state)
