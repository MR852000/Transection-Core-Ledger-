from fastapi import APIRouter
from reconciliation_engine import reconcile_accounts
from schemas import ReconciliationRequest

router = APIRouter(prefix="/reconciliation", tags=["reconciliation"])


@router.post("/run")
def run_reconciliation(payload: ReconciliationRequest):
    discrepancies = reconcile_accounts(payload.internal_ledger, payload.external_bank_feed)
    return {"discrepancy_count": len(discrepancies), "discrepancies": discrepancies}
