# Independent Security Review Checklist

Evidence-first checklist for an external or internal security review of QuantumAgilityTSL.

## Scope
- Scanner authorization and network isolation
- Evidence integrity (attestations, digests)
- Absence of private key collection
- Self-hosted defaults and lack of mandatory telemetry
- Supply-chain and reproducible build claims

## Review items
- [ ] Confirm network policy is fail-closed
- [ ] Confirm scanner never collects private keys or credentials
- [ ] Verify attestation digests match canonical reports
- [ ] Review RBAC and tenancy enforcement paths
- [ ] Inspect packaging for pinned dependencies and offline capability
- [ ] Validate that unknown observations are never treated as failures

## Outcome
Document findings, residual risks, and any required remediation. This checklist does not constitute a completed review.
