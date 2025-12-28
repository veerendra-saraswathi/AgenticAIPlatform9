import random
import time


def research_worker(state: dict) -> dict:
    time.sleep(0.3)
    return {
        "research": f"{state['vendor_name']} operates in regulated payment markets."
    }


def compliance_worker(state: dict) -> dict:
    time.sleep(0.4)
    return {
        "compliance": random.choice(["CLEAR", "REVIEW_REQUIRED"])
    }


def risk_worker(state: dict) -> dict:
    time.sleep(0.2)
    return {
        "risk_score": random.randint(30, 95)
    }
