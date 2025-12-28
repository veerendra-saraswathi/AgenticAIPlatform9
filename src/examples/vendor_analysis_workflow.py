"""
Vendor Analysis – End-to-End Agentic Workflow
Includes Memory (RAG) + Human-in-the-Loop governance.

Patterns used:
- Memory / RAG
- Prompt Chaining
- Routing
- Tool Use
- Reflection
- Retry / Fallback
- Human-in-the-Loop
"""

from src.patterns.memory.pattern import MemoryPattern
from src.patterns.prompt_chaining.pattern import PromptChainingPattern
from src.patterns.routing.pattern import RoutingPattern
from src.patterns.tool_use.pattern import ToolUsePattern
from src.patterns.reflection.pattern import ReflectionPattern
from src.patterns.retry.pattern import RetryPattern
from src.patterns.human_in_loop.pattern import HumanInTheLoopPattern

from src.core.execution_context import ExecutionContext, ExecutionMetadata
from src.examples.tools import vendor_risk_score
from src.examples.routing_rules import vendor_analysis_routing
from src.examples.reflection_rules import vendor_risk_reflection
from src.examples.memory_retriever import vendor_knowledge_retriever


# -------------------------
# Infrastructure stubs
# -------------------------

def dummy_llm_router(prompt, **kwargs):
    return {
        "text": f"[LLM OUTPUT] {prompt[:100]}"
    }


def emit_event(event, payload):
    print(f"[EVENT] {event}: {payload}")


# -------------------------
# Workflow
# -------------------------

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

    # -------------------------
    # Pattern Instantiation
    # -------------------------

    memory = MemoryPattern(retriever=vendor_knowledge_retriever)

    prompt_chain = PromptChainingPattern(
        prompts=[
            "Summarize what this vendor does using the provided context:",
            "Identify potential financial or compliance risks:"
        ]
    )

    router = RoutingPattern(rules=vendor_analysis_routing)
    tool = ToolUsePattern()
    reflection = ReflectionPattern(evaluator=vendor_risk_reflection)
    retry = RetryPattern(max_retries=2)
    human_loop = HumanInTheLoopPattern()

    # -------------------------
    # Initial State
    # -------------------------

    state = {
        "input": "Acme Payments Ltd is a mid-size payment processor operating in APAC.",
        "intent": "vendor_risk",
        "vendor_name": "Acme Payments Ltd"
    }

    # -------------------------
    # STEP 1: MEMORY / RAG
    # -------------------------

    print("\n=== STEP 1: MEMORY LOOKUP ===")
    state = memory.execute(state, context)

    # -------------------------
    # STEP 2: PROMPT CHAINING
    # -------------------------

    print("\n=== STEP 2: PROMPT CHAINING ===")
    state = prompt_chain.execute(state, context)

    # -------------------------
    # STEP 3: ROUTING
    # -------------------------

    print("\n=== STEP 3: ROUTING ===")
    state = router.execute(state, context)

    # -------------------------
    # STEP 4: TOOL → REFLECTION → RETRY / HITL LOOP
    # -------------------------

    print("\n=== STEP 4: TOOL → REFLECTION → RETRY / HITL LOOP ===")

    for step in range(5):  # HARD SAFETY LIMIT
        print(f"\n--- LOOP ITERATION {step} ---")

        route = state["route"]

        # ---- Act ----
        if route["type"] == "tool":
            state["tool"] = route["name"]
            state["tool_input"] = {
                "vendor_name": state["vendor_name"]
            }
            state = tool.execute(state, context)

        # ---- Evaluate ----
        state = reflection.execute(state, context)

        # ---- Stabilize ----
        state = retry.execute(state, context)

        # ---- Escalate to Human ----
        if state.get("retry_exhausted"):
            print("🧑 Escalating to human reviewer.")
            state = human_loop.execute(state, context)
            break

        # ---- Accept ----
        if not state.get("retry"):
            print("✅ Risk analysis accepted.")
            break

        print("🔁 Retrying risk analysis...")

    # -------------------------
    # FINAL STATE
    # -------------------------

    print("\n=== FINAL DECISION STATE ===")
    print(state)
