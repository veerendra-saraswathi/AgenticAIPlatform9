from src.patterns.parallel.pattern import ParallelPattern
from src.core.execution_context import ExecutionContext, ExecutionMetadata
from src.examples.parallel_tasks import (
    sanctions_check,
    fraud_signal_check,
    reputation_check
)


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

    parallel = ParallelPattern(max_workers=3)

    state = {
        "parallel_tasks": [
            sanctions_check,
            fraud_signal_check,
            reputation_check
        ]
    }

    final_state = parallel.execute(state, context)

    print("\nFINAL PARALLEL RESULTS:\n", final_state["parallel_results"])
