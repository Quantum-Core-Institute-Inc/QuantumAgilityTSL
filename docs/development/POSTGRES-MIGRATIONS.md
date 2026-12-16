# PostgreSQL migrations

## Goal
Durable multi-user data for assets, reports, fleet, and tenancy.

## Checklist
- [ ] Implement Django models (Organization, Asset, Report, FleetSnapshot, FleetAlert, AuditEvent)
- [ ] Generate initial migrations
- [ ] Wire `db_config.py` into Django settings
- [ ] Add PostgreSQL service to self-hosted Compose
- [ ] Document backup and restore

## Verification
- Fresh database applies migrations cleanly
- Smoke write/read of an Asset and Report succeeds
