from pydantic import BaseModel, Field
from typing import Dict, List, Optional


class TransactionRequest(BaseModel):
    debit_account: str
    credit_account: str
    amount: float = Field(gt=0)
    memo: Optional[str] = ""


class LedgerRecord(BaseModel):
    debit: float
    credit: float


class IntegrityCheckRequest(BaseModel):
    records: List[LedgerRecord]


class ReconciliationRequest(BaseModel):
    internal_ledger: Dict[str, float]
    external_bank_feed: Dict[str, float]
