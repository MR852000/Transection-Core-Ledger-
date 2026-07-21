"""
Real-Time Reconciliation Engine
Compares internal ledger entries against an external bank feed.
"""


def reconcile_accounts(internal_ledger: dict, external_bank_feed: dict) -> list:
    """Returns a list of discrepancy dicts: {tx_id, reason}."""
    discrepancies = []

    for tx_id, amount in internal_ledger.items():
        if tx_id not in external_bank_feed:
            discrepancies.append({"tx_id": tx_id, "reason": "Missing in Bank Feed"})
        elif external_bank_feed[tx_id] != amount:
            discrepancies.append({"tx_id": tx_id, "reason": "Amount Mismatch"})

    for tx_id in external_bank_feed:
        if tx_id not in internal_ledger:
            discrepancies.append({"tx_id": tx_id, "reason": "Missing in Internal Ledger"})

    return discrepancies
