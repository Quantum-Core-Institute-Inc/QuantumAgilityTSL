# Production PostgreSQL Backends

## Models to persist
- Assets
- Authorizations
- Scan reports
- Fleet CBOM snapshots
- Tenancy records

## Next implementation steps
1. Add Django models (or equivalent) with migrations.
2. Configure PostgreSQL connection via environment variables.
3. Migrate lightweight stores to the new models.
4. Document backup and migration procedures.
