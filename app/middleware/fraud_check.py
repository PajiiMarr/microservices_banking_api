import os

FRAUD_THRESHOLD = float(os.getenv("FRAUD_THRESHOLD", 10000))

def is_suspicious(amount: float) -> bool:
    """Flags transfers above threshold as suspicious (mock fraud check)."""
    return amount > FRAUD_THRESHOLD