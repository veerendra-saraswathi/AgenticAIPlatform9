from src.patterns.prompt_chaining.pattern import PromptChainingPattern
from src.core.execution_context import ExecutionContext, ExecutionMetadata


def dummy_llm_router(prompt, **kwargs):
    return {"text": f"[LLM OUTPUT] {prompt[:80]}"}


def dummy_emit(event, payload):
    print(f"[EVENT] {event}: {payload}")


if __name__ == "__main__":
    context = ExecutionContext(
        metadata=ExecutionMetadata(),
        llm_router=dummy_llm_router,
        tools={},
        working_memory={},
        persistent_memory={},
        emit_event=dummy_emit
    )

    pattern = PromptChainingPattern(
        prompts=[
            "Summarize the following text",
            "Rewrite as bullet points"
        ]
    )

    state = {"input": "Agentic AI platforms enable autonomous enterprise workflows."}
    result = pattern.execute(state, context)

    print("\nFINAL RESULT:\n", result)
