# Platform & Enterprise Features Status

## Dashboard modernization
- Django dashboard exists; Chart.js wiring and modern UX remain partial.

## Production backends
- Tenancy and fleet stores currently use lightweight storage.
- Production database backends (e.g., PostgreSQL) are not fully wired.

## AI analysis
- Evidence-grounded AI analysis module exists but live model endpoint wiring is incomplete.

## Attestation key storage
- Key lifecycle lab exists; production attestation key storage integration is unfinished.

## Next steps
1. Complete Chart.js integration for key readiness and drift visualizations.
2. Add PostgreSQL-backed models for assets, reports, and fleet data with migrations.
3. Wire a configurable AI endpoint that only receives evidence-grounded inputs.
4. Integrate production key storage (e.g., HSM or cloud KMS observation path) for attestation keys.

These items move the platform from research prototype toward enterprise usability.
