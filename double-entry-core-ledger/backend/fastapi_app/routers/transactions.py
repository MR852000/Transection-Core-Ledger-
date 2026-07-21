from fastapi import APIRouter, HTTPException
from double_entry_logic import record_transaction, DoubleEntryError
from schemas import TransactionRequest

router = APIRouter(prefix="/transactions", tags=["transactions"])


@router.post("/")
def create_transaction(payload: TransactionRequest):
    try:
        return record_transaction(
            payload.debit_account, payload.credit_account, payload.amount, payload.memo or ""
        )
    except DoubleEntryError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
