from src.patterns.tool_use.pattern import ToolUsePattern
from src.core.execution_context import ExecutionContext, ExecutionMetadata
from src.examples.tools import vendor_risk_score


def dummy_llm_router(prompt, **kwargs):
    return {"text": "[LLM OUTPUT]"}


def emit_event(event, payload):
    print(f"[EVENT] {event}: {payload}")


if __name__ == "__main__":
    context = ExecutionContext(
        metadata=ExecutionMetadata(),
        llm_router=dummy_llm_router,
        tools={
            "vendor_risk_score": vendor_risk_score
        },
        working_memory={},
        persistent_memory={},
        emit_event=emit_event
    )

    pattern = ToolUsePattern()

    state = {
        "tool": "vendor_risk_score",
        "tool_input": {
            "vendor_name": "Acme Payments Ltd"
        }
    }

    result = pattern.execute(state, context)

    print("\nFINAL RESULT:\n", result)

