"""
ReactPy frontend for the Double-Entry Core Ledger.

Talks to:
  - FastAPI service (fast integrity/reconciliation checks + quick transaction preview)
  - Django REST Framework service (persisted accounts + journal entries)
"""
import os
import httpx
from reactpy import component, html, hooks, run

FASTAPI_URL = os.environ.get("FASTAPI_URL", "http://localhost:8001")
DJANGO_API_URL = os.environ.get("DJANGO_API_URL", "http://localhost:8000/api/ledger")


@component
def TransactionForm(on_created):
    debit, set_debit = hooks.use_state("")
    credit, set_credit = hooks.use_state("")
    amount, set_amount = hooks.use_state("")
    message, set_message = hooks.use_state("")

    async def submit(_event):
        try:
            async with httpx.AsyncClient() as client:
                resp = await client.post(
                    f"{FASTAPI_URL}/transactions/",
                    json={
                        "debit_account": debit,
                        "credit_account": credit,
                        "amount": float(amount or 0),
                    },
                    timeout=10,
                )
            if resp.status_code == 200:
                set_message("✅ Transaction is balanced and valid.")
                on_created(resp.json())
            else:
                set_message(f"❌ {resp.json().get('detail', 'Invalid transaction')}")
        except Exception as exc:
            set_message(f"⚠️ Could not reach FastAPI service: {exc}")

    return html.div(
        {"class_name": "card"},
        html.h3("Record a Transaction"),
        html.input(
            {
                "placeholder": "Debit account (e.g. Cash)",
                "value": debit,
                "on_change": lambda e: set_debit(e["target"]["value"]),
            }
        ),
        html.input(
            {
                "placeholder": "Credit account (e.g. Revenue)",
                "value": credit,
                "on_change": lambda e: set_credit(e["target"]["value"]),
            }
        ),
        html.input(
            {
                "placeholder": "Amount",
                "type": "number",
                "value": amount,
                "on_change": lambda e: set_amount(e["target"]["value"]),
            }
        ),
        html.button({"on_click": submit}, "Submit"),
        html.p(message),
    )


@component
def IntegrityChecker():
    result, set_result = hooks.use_state(None)

    async def check(_event):
        # Demo payload — in a real UI this would pull live records from Django.
        records = [{"debit": 500, "credit": 0}, {"debit": 0, "credit": 500}]
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                f"{FASTAPI_URL}/integrity/validate", json={"records": records}, timeout=10
            )
        set_result(resp.json())

    return html.div(
        {"class_name": "card"},
        html.h3("Balance Integrity Check"),
        html.button({"on_click": check}, "Run Integrity Check"),
        html.pre(str(result)) if result else html.p("No check run yet."),
    )


@component
def RecentTransactions(entries):
    return html.div(
        {"class_name": "card"},
        html.h3("Recent Transactions (this session)"),
        html.ul(
            [
                html.li(
                    {"key": str(i)},
                    f"{e['debit_account']} -> {e['credit_account']} : {e['amount']}",
                )
                for i, e in enumerate(entries)
            ]
        )
        if entries
        else html.p("No transactions yet."),
    )


@component
def App():
    entries, set_entries = hooks.use_state([])

    def on_created(entry):
        set_entries(lambda prev: [entry, *prev][:10])

    return html.div(
        {"style": {"max_width": "640px", "margin": "40px auto", "font_family": "sans-serif"}},
        html.h1("📒 Double-Entry Core Ledger"),
        html.p("ReactPy frontend — Django REST Framework + FastAPI backend"),
        TransactionForm(on_created),
        IntegrityChecker(),
        RecentTransactions(entries),
    )


if __name__ == "__main__":
    run(App, host="0.0.0.0", port=int(os.environ.get("PORT", 8002)))
