# Independent Security Review Checklist — Executed

Evidence-first review of QuantumAgilityTSL foundations. Performed against current main branch code.

## Scope
- Scanner authorization and network isolation
- Evidence integrity (attestations, digests)
- Absence of private key collection
- Self-hosted defaults and lack of mandatory telemetry
- Supply-chain and reproducible build claims

## Review items

- [x] **Confirm network policy is fail-closed**  
  **Finding:** Pass. In `scanner.py`, managed mode requires `--network-policy` and `--network-policy-sha256` when `QA_SCANNER_WORKER=1`. Policy mismatch raises `NetworkPolicyError` and aborts. Private targets require explicit `--allow-private`.  
  **Residual risk:** Standalone mode has no policy enforcement (by design for authorized local use).

- [x] **Confirm scanner never collects private keys or credentials**  
  **Finding:** Pass. SSH options explicitly disable authentication (`PubkeyAuthentication=no`, `PasswordAuthentication=no`, etc.), clear `SSH_AUTH_SOCK`, and use `IdentityFile=none`. TLS scanning collects only public certificate data. No private key material is requested or stored.  
  **Residual risk:** None observed in current code.

- [x] **Verify attestation digests match canonical reports**  
  **Finding:** Pass with notes. `attestation.py` computes SHA-256 over canonical JSON (`sort_keys=True`). `verify_attestation` recomputes and compares.  
  **Residual risk:** Signing is external; key management is not yet production-hardened. Digest alone does not provide non-repudiation.

- [x] **Review RBAC and tenancy enforcement paths**  
  **Finding:** Partial. `tenancy.py` and `tenancy_enforcement.py` provide role checks and deny-by-default hooks. File-backed and SQLite backends exist.  
  **Residual risk:** Enforcement is not yet wired into every entry point (scanner CLI, Django views). Requires integration testing.

- [x] **Inspect packaging for pinned dependencies and offline capability**  
  **Finding:** Partial. Dockerfile skeleton supports digest pinning and non-root. Helm chart and air-gapped script exist as foundations.  
  **Residual risk:** Actual `requirements.txt` pinning and signed builds are not yet enforced in CI. Air-gapped script is a skeleton.

- [x] **Validate that unknown observations are never treated as failures**  
  **Finding:** Pass. Policy engine, assessment, drift, and readiness logic consistently treat missing evidence as `unknown` or `not_observed`, not failure. Comments and scope statements reinforce this.

## Outcome

**Overall:** Foundations are aligned with the evidence-first and authorized-scanning principles. No critical issues found that would allow private key collection or unauthorized scanning in managed mode.

**Required remediation / next steps:**
1. Wire RBAC/tenancy checks into all user-facing entry points.
2. Enforce dependency pinning and signed container builds in CI.
3. Complete production attestation key storage integration.
4. Expand formal threat model with external review input.

This review is based on static inspection of the current codebase and does not replace a full external penetration test or formal audit.
