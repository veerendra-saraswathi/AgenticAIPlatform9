from typing import Dict, Any
from src.core.pattern import AgenticPattern
from src.core.execution_context import ExecutionContext


class ToolUsePattern(AgenticPattern):
    """
    Executes a registered tool using inputs from state.

    Expected state shape:
    {
        "tool": "<tool_name>",
        "tool_input": { ... }
    }
    """

    name = "tool_use"

    def execute(
        self,
        state: Dict[str, Any],
        context: ExecutionContext
    ) -> Dict[str, Any]:

        tool_name = state.get("tool")
        tool_input = state.get("tool_input", {})

        if not tool_name:
            raise ValueError("ToolUsePattern requires 'tool' in state")

        if tool_name not in context.tools:
            raise ValueError(f"Tool '{tool_name}' is not registered")

        context.emit_event(
            "tool_invocation_start",
            {
                "tool": tool_name,
                "trace_id": context.metadata.trace_id,
                "input": tool_input,
            }
        )

        try:
            result = context.tools[tool_name](**tool_input)
        except Exception as e:
            context.emit_event(
                "tool_invocation_error",
                {
                    "tool": tool_name,
                    "error": str(e),
                }
            )
            raise

        context.emit_event(
            "tool_invocation_end",
            {
                "tool": tool_name,
                "trace_id": context.metadata.trace_id,
            }
        )

        return {
            **state,
            "tool_result": result
        }

