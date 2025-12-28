def vendor_risk_planner(state: dict) -> list:
    """
    Simple deterministic planner.
    (Later: replace with LLM-based planning)
    """

    intent = state.get("intent")

    if intent == "vendor_risk_assessment":
        return [
            "research_agent",
            "compliance_agent",
            "risk_agent"
        ]

    return []
