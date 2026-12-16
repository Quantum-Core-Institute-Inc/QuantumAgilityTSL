# Dashboard modernization and PostgreSQL backends

## Dashboard
- Wire Chart.js for readiness trends, hybrid coverage, and fleet alerts.
- Replace static placeholders with data from the persistence layer.
- Keep the evidence-first messaging (unknown ≠ failed).

## PostgreSQL
- Implement Django models for Organization, Asset, Report, FleetSnapshot, FleetAlert, AuditEvent (see POSTGRES-MODELS.md).
- Generate and apply migrations.
- Wire `db_config.py` into Django settings.
- Add a Compose service for PostgreSQL in the self-hosted stack.
- Provide a one-time import path from existing file-backed stores.

## Verification
- Dashboard renders live data from PostgreSQL in the self-hosted stack.
- Migrations apply cleanly on a fresh database.
