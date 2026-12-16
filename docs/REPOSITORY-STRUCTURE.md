# Repository Structure

QuantumAgilityTSL follows a clear layout for maintainability.

## Top-level

| Path | Purpose |
|------|---------|
| `docs/` | User guides, deployment, security review, threat model, phase notes |
| `adapters/` | External system connectors (CBOM, KMS, HSM) |
| `probes/` | Protocol probes (DTLS, QUIC, IPsec) |
| `playbooks/` | Guided migration playbooks |
| `templates/` | Django HTML templates |
| `packaging/` | Dockerfile, Helm chart, air-gap scripts |
| `examples/` | Example policies and usage |
| `.github/` | CI workflows, issue/PR templates |

## Core modules (root for now)

Core observation, scoring, and platform modules currently live at the repository root for compatibility with existing imports and tests. Future refactoring may move them under a `quantumagility/` package.

## Best practices applied

- Community health files: `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, `SUPPORT.md`
- Clear separation of documentation, adapters, probes, and packaging
- Evidence-first and authorized-scanning principles documented in multiple places
- Apache-2.0 attribution preserved

See also the [User Guide](USER-GUIDE.md) and [Deployment Guide](DEPLOYMENT.md).
