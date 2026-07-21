import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_create_transaction():
    resp = client.post(
        "/transactions/",
        json={"debit_account": "Cash", "credit_account": "Revenue", "amount": 100},
    )
    assert resp.status_code == 200
    assert float(resp.json()["amount"]) == 100.0


def test_create_transaction_rejects_invalid():
    resp = client.post(
        "/transactions/",
        json={"debit_account": "Cash", "credit_account": "Cash", "amount": 100},
    )
    assert resp.status_code == 422


def test_validate_integrity():
    resp = client.post(
        "/integrity/validate",
        json={"records": [{"debit": 100, "credit": 0}, {"debit": 0, "credit": 100}]},
    )
    assert resp.status_code == 200
    assert resp.json()["is_balanced"] is True


def test_reconciliation():
    resp = client.post(
        "/reconciliation/run",
        json={
            "internal_ledger": {"tx1": 100},
            "external_bank_feed": {"tx1": 90},
        },
    )
    assert resp.status_code == 200
    assert resp.json()["discrepancy_count"] == 1
