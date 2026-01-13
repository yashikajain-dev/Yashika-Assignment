import numpy as np
from fastapi import HTTPException

def validate_quantity(quantity: int):
    if quantity < 1:
        raise HTTPException(
            status_code=400,
            detail="Quantity must be at least 1"
        )

def validate_price(price: float):
    if price <= 0:
        raise HTTPException(
            status_code=400,
            detail="Price must be greater than zero"
        )

def validate_revenue_outlier(price: float, quantity: int, historical_revenue):
    new_revenue = price * quantity
    threshold = np.percentile(historical_revenue, 99)

    if new_revenue > threshold:
        raise HTTPException(
            status_code=400,
            detail="Transaction revenue exceeds allowed threshold"
        )

def normalize_payment_method(method: str) -> str:
    return method.lower().replace(" ", "")

ALLOWED_STATUSES = {"completed", "pending", "failed", "unknown"}

def validate_transaction_status(status: str):
    if status.lower() not in ALLOWED_STATUSES:
        raise HTTPException(
            status_code=400,
            detail="Invalid transaction status"
        )
