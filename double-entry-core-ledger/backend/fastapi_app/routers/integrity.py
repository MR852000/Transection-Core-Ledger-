from fastapi import APIRouter
from balance_integrity_check import validate_ledger_integrity
from schemas import IntegrityCheckRequest

router = APIRouter(prefix="/integrity", tags=["integrity"])


@router.post("/validate")
def validate_integrity(payload: IntegrityCheckRequest):
    records = [r.model_dump() for r in payload.records]
    return validate_ledger_integrity(records)
