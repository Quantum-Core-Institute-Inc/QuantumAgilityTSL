# Threat Model — QuantumAgilityTSL

Evidence-first threat model for the Quantum Core Institute cryptographic agility platform.

## Assets
- Observational reports, inventories, and CBOMs
- Authorization and network policy records
- Attestation digests and signatures
- Scanner, assessment, and policy engine code
- Tenant and RBAC configuration

## Actors
- Authorized operators
- External attackers attempting unauthorized scans
- Compromised dependencies or supply chain
- Malicious or compromised internal users

## STRIDE Analysis

| Threat | Category | Mitigation | Residual Risk |
|--------|----------|------------|---------------|
| Unauthorized scanning of non-approved targets | Spoofing / Elevation | Fail-closed network policy in managed mode; explicit private approval | Standalone mode relies on operator discipline |
| Tampering with observational evidence | Tampering | Canonical digests + optional external signatures | Key management not yet production-hardened |
| Inference that missing data equals failure | Repudiation / Information disclosure | Consistent `unknown ≠ failed` semantics across policy, assessment, and drift | Requires ongoing reviewer discipline |
| Collection of private keys or credentials | Information disclosure | SSH auth disabled; TLS collects only public certs; no credential prompts | None observed |
| Supply-chain compromise | Tampering | Reproducible build notes, provenance tracking, offline packaging skeleton | Actual pinning and signed builds not yet enforced in CI |
| RBAC bypass | Elevation of privilege | Tenancy + RBAC scaffolds with deny-by-default hooks | Not yet wired into every entry point |
| Denial of service via unbounded scanning | Denial of service | Output limits, deadlines, concurrency controls | Large-fleet tuning still foundational |
| Telemetry or data exfiltration | Information disclosure | Self-hosted by default; no mandatory outbound calls | Live AI endpoint is opt-in and evidence-grounded |

## Assumptions
- Scanning occurs only on authorized targets.
- No private key material is ever collected.
- Operators understand that unknown observations are not failures.
- Self-hosted deployment; no mandatory telemetry.

## External Input / Expanded Considerations
- **Attestation key lifecycle:** External review should examine key generation, storage, rotation, and revocation procedures once production storage is integrated.
- **Multi-tenant isolation:** Confirm that tenant data cannot leak across boundaries once database backends are fully wired.
- **AI analysis boundary:** Live model calls must remain strictly evidence-grounded and must not be allowed to invent observations.
- **Container signing:** cosign or equivalent should be enforced before any production image is published.

## Next Steps
- Wire RBAC into all entry points and add integration tests.
- Enforce dependency pinning and signed builds in CI.
- Complete production attestation key storage.
- Schedule external review against this expanded model.

This model is living documentation and should be updated as the platform hardens.
