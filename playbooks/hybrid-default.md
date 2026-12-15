# Hybrid Default Key Exchange Playbook

Evidence-first guided migration steps. Only execute on authorized systems.

## Preconditions
- Endpoint inventory shows hybrid groups are offered.
- Staging environment available.
- Rollback plan documented.

## Steps
1. Confirm current negotiated group via scanner report.
2. In staging, set hybrid group (e.g. X25519MLKEM768) as preferred.
3. Re-scan and record new negotiated group.
4. Measure handshake success rate and latency.
5. If successful, promote configuration to production with monitoring.
6. Retain classical fallback and document rollback procedure.

## Rollback
- Revert preference order.
- Re-scan to confirm classical negotiation.
- Record timing and success.

## Evidence to collect
- Before/after scanner reports
- Configuration diff
- Drill timing (see fire_drill.py)
