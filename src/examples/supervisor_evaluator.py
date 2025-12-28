def vendor_risk_team_evaluator(state: dict) -> dict:
    """
    Enterprise-style team evaluation logic.
    """

    results = state.get("worker_results", {})

    compliance = results.get("compliance_agent", {}).get("compliance")
    risk_score = results.get("risk_agent", {}).get("risk_score", 0)

    if compliance == "REVIEW_REQUIRED":
        return {
            "decision": "escalate",
            "reason": "Compliance review required"
        }

    if risk_score > 80:
        return {
            "decision": "retry",
            "reason": "High risk score – retry with additional checks"
        }

    return {
        "decision": "accept",
        "reason": "Risk within acceptable bounds"
    }
