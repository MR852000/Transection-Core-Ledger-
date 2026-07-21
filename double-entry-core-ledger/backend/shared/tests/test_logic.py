import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import pytest
from double_entry_logic import record_transaction, DoubleEntryError
from balance_integrity_check import validate_ledger_integrity
from reconciliation_engine import reconcile_accounts


def test_record_transaction_valid():
    tx = record_transaction("Cash", "Revenue", 100)
    assert tx["debit_account"] == "Cash"
    assert tx["amount"] == "100"


def test_record_transaction_rejects_negative():
    with pytest.raises(DoubleEntryError):
        record_transaction("Cash", "Revenue", -5)


def test_record_transaction_rejects_same_account():
    with pytest.raises(DoubleEntryError):
        record_transaction("Cash", "Cash", 10)


def test_validate_ledger_integrity_balanced():
    records = [{"debit": 100, "credit": 0}, {"debit": 0, "credit": 100}]
    assert validate_ledger_integrity(records)["is_balanced"] is True


def test_validate_ledger_integrity_unbalanced():
    records = [{"debit": 100, "credit": 0}, {"debit": 0, "credit": 90}]
    assert validate_ledger_integrity(records)["is_balanced"] is False


def test_reconcile_accounts_flags_mismatch():
    internal = {"tx1": 100, "tx2": 50}
    external = {"tx1": 100, "tx2": 55}
    diffs = reconcile_accounts(internal, external)
    assert any(d["tx_id"] == "tx2" for d in diffs)
