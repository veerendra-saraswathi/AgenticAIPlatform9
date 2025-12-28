from src.patterns.routing.pattern import RoutingPattern
from src.patterns.tool_use.pattern import ToolUsePattern
from src.core.execution_context import ExecutionContext, ExecutionMetadata
from src.examples.tools import vendor_risk_score
from src.examples.routing_rules import vendor_analysis_routing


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

    # 1. Routing
    routing = RoutingPattern(rules=vendor_analysis_routing)

    state = {
        "intent": "vendor_risk",
        "vendor_name": "Acme Payments Ltd"
    }

    routed_state = routing.execute(state, context)

    # 2. Act on route
    route = routed_state["route"]

    if route["type"] == "tool":
        tool_pattern = ToolUsePattern()
        routed_state["tool"] = route["name"]
        routed_state["tool_input"] = {
            "vendor_name": routed_state["vendor_name"]
        }
        final_state = tool_pattern.execute(routed_state, context)
    else:
        final_state = routed_state

    print("\nFINAL STATE:\n", final_state)
