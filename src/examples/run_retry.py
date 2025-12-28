from src.patterns.tool_use.pattern import ToolUsePattern
from src.patterns.reflection.pattern import ReflectionPattern
from src.patterns.retry.pattern import RetryPattern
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

    tool = ToolUsePattern()
    reflection = ReflectionPattern(evaluator=vendor_risk_reflection)
    retry = RetryPattern(max_retries=2)

    state = {
        "tool": "vendor_risk_score",
        "tool_input": {
            "vendor_name": "Acme Payments Ltd"
        }
    }

    for step in range(5):  # hard safety loop
        print(f"\n--- STEP {step} ---")

        state = tool.execute(state, context)
        state = reflection.execute(state, context)
        state = retry.execute(state, context)

        if state.get("retry_exhausted"):
            print("❌ Retry exhausted. Escalating.")
            break

        if not state.get("retry"):
            print("✅ Accepted.")
            break

        print("🔁 Retrying...")
