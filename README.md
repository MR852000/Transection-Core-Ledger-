# Double-Entry Core Ledger — Full-Stack Python

A full-stack ledger system: **Django REST Framework** (persistence, auth, admin)
+ **FastAPI** (fast validation/reconciliation) + **ReactPy** (frontend) +
**PostgreSQL** + **GitHub Actions CI/CD**.

## Architecture

```
                    ┌─────────────────────┐
                    │   ReactPy Frontend   │  :8002
                    │  (Python, no JS/npm) │
                    └──────────┬───────────┘
                               │ HTTP
                 ┌─────────────┴─────────────┐
                 ▼                           ▼
     ┌───────────────────────┐   ┌───────────────────────┐
     │  Django REST Framework │   │       FastAPI          │
     │  :8000                 │   │       :8001            │
     │  - Auth (JWT)          │   │  - Transaction preview  │
     │  - Account / Journal   │   │  - Integrity check      │
     │    Entry persistence   │   │  - Reconciliation       │
     │  - Admin UI            │   │                         │
     └───────────┬─────────────┘   └───────────┬─────────────┘
                 │                              │
                 ▼                              │
        ┌──────────────────┐                    │
        │   PostgreSQL 16   │                    │
        └──────────────────┘                    │
                                                  ▼
                                 ┌───────────────────────────┐
                                 │  backend/shared/           │
                                 │  double_entry_logic.py     │
                                 │  balance_integrity_check.py│
                                 │  reconciliation_engine.py  │
                                 └───────────────────────────┘
```

Why two backends: Django REST Framework owns the durable, authenticated
data model (accounts, journal entries, users) and the admin UI. FastAPI
wraps the same core ledger logic (`backend/shared/`) as small, fast,
stateless endpoints for validation and reconciliation — the kind of calls
you might fire many times per second from a UI or another service.

## Project layout

```
backend/
  shared/              # Pure ledger logic, imported by both backends
  django_app/          # DRF service: accounts, journal entries, auth, admin
  fastapi_app/         # FastAPI service: validate / reconcile / preview-transaction
frontend/
  reactpy_app/         # ReactPy UI
database/
  init.sql             # Runs once on first Postgres container creation
.github/workflows/
  ci-cd.yml            # Lint, test, build & push images, deploy hook
docker-compose.yml     # Runs everything together locally
```

## Run everything with Docker Compose

```bash
docker compose up --build
```

- Django admin/API: http://localhost:8000/api/ledger/accounts/
- FastAPI docs: http://localhost:8001/docs
- ReactPy frontend: http://localhost:8002

Create a superuser for the Django admin:
```bash
docker compose exec django python manage.py createsuperuser
```

## Run services individually (no Docker)

**Django (backend/django_app):**
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8000
```

**FastAPI (backend/fastapi_app):**
```bash
pip install -r requirements.txt
uvicorn main:app --reload --port 8001
```

**ReactPy (frontend/reactpy_app):**
```bash
pip install -r requirements.txt
python app.py
```

## Tests

```bash
# shared logic
cd backend/shared && pytest

# Django
cd backend/django_app && pytest

# FastAPI
cd backend/fastapi_app && pytest
```

## CI/CD (GitHub Actions)

`.github/workflows/ci-cd.yml` runs on every push/PR to `main`:

1. **test-shared / test-django / test-fastapi** — lint (flake8) + pytest,
   Django tests run against a real Postgres service container.
2. **build-and-push** *(main branch only)* — builds Docker images for all
   three services and pushes them to GitHub Container Registry
   (`ghcr.io/<your-org>/<repo>-{django,fastapi,frontend}`).
3. **deploy** *(main branch only)* — calls a `DEPLOY_WEBHOOK_URL` repo
   secret if you've set one (e.g. a Render/Fly.io/Railway deploy hook, or
   your own webhook that pulls the new images on your server). If the
   secret isn't set, this step just logs the published image tags so you
   can deploy manually.

To wire up real deployment, add these repository secrets:
- `DEPLOY_WEBHOOK_URL` — your host's deploy-hook URL, **or**
- swap the `deploy` job for `appleboy/ssh-action` (SSH + `docker compose pull && up -d`)
  if you're deploying to your own VM/EC2 instance.

## Pushing this to GitHub

```bash
git init
git add .
git commit -m "Full-stack double-entry ledger: DRF + FastAPI + ReactPy + Postgres + CI/CD"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

GitHub Actions will pick up `.github/workflows/ci-cd.yml` automatically —
no extra setup needed for the test/lint/build stages.

## Notes on the original files

`balance_integrity_check.py`, `double_entry_logic.py`, and
`reconciliation_engine.py` from your upload are preserved as the core
logic in `backend/shared/`, lightly hardened (Decimal math, custom
exception, structured discrepancy output) so both backends can share
one source of truth for accounting rules. Your `requriment.txt` mixed
real pip packages with standard-library module names (`timezone`,
`random`, `re`, `shutil`) — those aren't installable packages, so they've
been dropped; each service now has its own accurate `requirements.txt`.
