"""
Double-Entry Accounting Logic
Core module shared by the Django (DRF) and FastAPI services.
"""
from decimal import Decimal
from datetime import datetime, timezone


class DoubleEntryError(ValueError):
    """Raised when a transaction violates double-entry accounting rules."""


def record_transaction(debit_acct: str, credit_acct: str, amount, memo: str = "") -> dict:
    """
    Builds a balanced double-entry transaction record.

    Every transaction touches exactly two accounts: one debit, one credit,
    for the same amount, so the books always stay in balance.
    """
    amount = Decimal(str(amount))

    if amount <= 0:
        raise DoubleEntryError("Transaction amount must be positive")
    if debit_acct == credit_acct:
        raise DoubleEntryError("Debit and credit accounts must differ")

    return {
        "debit_account": debit_acct,
        "credit_account": credit_acct,
        "amount": str(amount),
        "memo": memo,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
