import random
import time


def vendor_risk_score(vendor_name: str) -> dict:
    """
    Mock external service.
    Simulates latency + scoring.
    """
    time.sleep(0.3)

    score = random.randint(20, 95)

    return {
        "vendor": vendor_name,
        "risk_score": score,
        "risk_level": (
            "HIGH" if score > 75 else
            "MEDIUM" if score > 40 else
            "LOW"
        )
    }
