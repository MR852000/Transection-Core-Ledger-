"""
FastAPI service: high-throughput ledger validation & reconciliation.
Runs alongside the Django REST Framework service, which owns
persistence, auth and the durable Account/JournalEntry records.
"""
import os
import sys

# Make the shared ledger-logic package importable.
# Local dev: backend/fastapi_app/main.py -> backend/shared
# Docker:    /app/main.py               -> /app/shared  (set via SHARED_PATH)
_default_shared = os.path.join(os.path.dirname(__file__), "..", "shared")
SHARED_PATH = os.path.abspath(os.environ.get("SHARED_PATH", _default_shared))
if SHARED_PATH not in sys.path:
    sys.path.insert(0, SHARED_PATH)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import transactions, integrity, reconciliation

app = FastAPI(
    title="Double-Entry Ledger — FastAPI Service",
    description="Fast validation, integrity checks, and reconciliation for the ledger.",
    version="1.0.0",
)

allowed_origins = os.environ.get(
    "CORS_ALLOWED_ORIGINS", "http://localhost:8002,http://localhost:3000"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(transactions.router)
app.include_router(integrity.router)
app.include_router(reconciliation.router)


@app.get("/health")
def health():
    return {"status": "ok"}
