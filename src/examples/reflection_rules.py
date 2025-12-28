def vendor_risk_reflection(state: dict) -> dict:
    """
    Evaluates vendor risk score result.
    """

    tool_result = state.get("tool_result")

    if not tool_result:
        return {
            "decision": "retry",
            "reason": "Missing tool result"
        }

    score = tool_result.get("risk_score", 0)

    if score >= 50:
        return {
            "decision": "accept",
            "reason": "Risk score sufficient"
        }

    return {
        "decision": "retry",
        "reason": "Risk score too low, retry with more data"
    }
