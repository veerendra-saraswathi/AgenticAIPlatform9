from src.patterns.tool_use.pattern import ToolUsePattern
from src.patterns.reflection.pattern import ReflectionPattern
from src.core.execution_context import ExecutionContext, ExecutionMetadata
from src.examples.tools import vendor_risk_score
from src.examples.reflection_rules import vendor_risk_reflection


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

    # 1. Execute tool
    tool_pattern = ToolUsePattern()

    state = {
        "tool": "vendor_risk_score",
        "tool_input": {
            "vendor_name": "Acme Payments Ltd"
        }
    }

    state = tool_pattern.execute(state, context)

    # 2. Reflect on result
    reflection = ReflectionPattern(evaluator=vendor_risk_reflection)
    final_state = reflection.execute(state, context)

    print("\nFINAL STATE:\n", final_state)
