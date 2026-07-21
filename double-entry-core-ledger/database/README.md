# Database

PostgreSQL 16, provisioned via `docker-compose.yml` (service `db`).

- Schema is owned by Django migrations (`backend/django_app/ledger/migrations`).
- `init.sql` runs once on first container creation, before any migration,
  for extensions/seed data only — do not put table definitions here.
- Connection string is passed as `DATABASE_URL` to the Django service.

Local (non-docker) development defaults to SQLite automatically when
`DATABASE_URL` is unset (see `backend/django_app/config/settings.py`).
