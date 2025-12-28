import time
import random


def sanctions_check():
    time.sleep(0.4)
    return {"sanctions": random.choice(["CLEAR", "FLAG"])}


def fraud_signal_check():
    time.sleep(0.3)
    return {"fraud_risk": random.randint(0, 100)}


def reputation_check():
    time.sleep(0.2)
    return {"reputation_score": random.randint(1, 10)}
