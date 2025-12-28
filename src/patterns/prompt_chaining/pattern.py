from typing import Dict, Any, List
from src.core.pattern import AgenticPattern
from src.core.execution_context import ExecutionContext


class PromptChainingPattern(AgenticPattern):
    name = "prompt_chaining"

    def __init__(self, prompts: List[str]):
        self.prompts = prompts

    def execute(
        self,
        state: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:

        output = state.get("input", "")

        context.emit_event(
            "pattern_start",
            {"pattern": self.name, "trace_id": context.metadata.trace_id}
        )

        for prompt in self.prompts:
            response = context.llm_router(
                prompt=f"{prompt}\n\n{output}",
                model_hint="reasoning"
            )
            output = response["text"]

        context.emit_event(
            "pattern_end",
            {"pattern": self.name}
        )

        return {**state, "output": output}
