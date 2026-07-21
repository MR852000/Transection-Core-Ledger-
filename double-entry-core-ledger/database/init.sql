-- Runs once when the Postgres container is first created.
-- Django's migrations create the actual tables; this file is a hook
-- for any extensions or seed data you want available before migration.
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
