# Threat Modeling Notes

Evidence-first threat model skeleton for the QuantumAgilityTSL platform.

## Assets
- Observational reports and inventories
- Authorization records
- Scanner and assessment code

## Threats
- Unauthorized scanning (mitigated by network policy and authorization checks)
- Tampering with evidence (mitigated by attestations and digests)
- Inference of absence from missing observations (mitigated by unknown ≠ failed principle)
- Supply-chain compromise of dependencies (mitigated by reproducible builds and provenance)

## Assumptions
- Scanning occurs only on authorized targets
- No private key material is collected
- Self-hosted by default; no mandatory telemetry

## Next steps
- Independent security review
- Formal threat model (STRIDE or equivalent) against the full platform
- Attestation key management design
