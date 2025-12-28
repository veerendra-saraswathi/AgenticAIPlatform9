def vendor_analysis_routing(state: dict) -> dict:
    """
    Simple deterministic routing rules.
    """

    intent = state.get("intent")

    if intent == "vendor_risk":
        return {
            "type": "tool",
            "name": "vendor_risk_score"
        }

    return {
        "type": "llm",
        "name": "default_reasoning"
    }
