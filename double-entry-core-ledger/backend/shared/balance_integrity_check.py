"""
Balance Integrity & Accounting Zero-Sum Validator
Confirms total debits equal total credits across a batch of ledger records.
"""
from decimal import Decimal


def validate_ledger_integrity(ledger_records: list) -> dict:
    """Validates that total debits equal total credits across all accounts."""
    total_debits = sum(Decimal(str(r["debit"])) for r in ledger_records)
    total_credits = sum(Decimal(str(r["credit"])) for r in ledger_records)
    variance = total_debits - total_credits

    return {
        "is_balanced": variance == 0,
        "total_debits": str(total_debits),
        "total_credits": str(total_credits),
        "variance": str(variance),
        "record_count": len(ledger_records),
    }
