# Security review, full CBOM, and blocking CI

## Security assurance
- Independent security review checklist
- Formal threat model expansion (including external input)
- Clear prototype vs. production-ready boundary in docs

## Full CBOM
- Software + infrastructure CBOM with provenance
- Source attribution for each cryptographic asset
- Export formats aligned with CycloneDX where applicable

## Blocking CI quality gates
- Make mypy blocking once package layout is stable
- Add or enable security scanning checks as required status checks
- Document the required checks in CONTRIBUTING.md

## Verification
- Threat model document is reviewed and versioned
- Full CBOM export includes provenance fields
- CI fails when mypy or security checks fail
