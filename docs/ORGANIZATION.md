# Repository Organization Best Practices

Applied to QuantumAgilityTSL.

## Applied

1. **Community health files** — CODE_OF_CONDUCT, CONTRIBUTING, SECURITY, SUPPORT, GOVERNANCE already present.
2. **Issue and PR templates** — Added under `.github/` for consistent contributions.
3. **Documentation index** — `docs/` contains user guide, deployment guide, security review, threat model, phase notes, and this structure guide.
4. **Separation of concerns**
   - `adapters/` — external connectors
   - `probes/` — protocol probes
   - `playbooks/` — migration guidance
   - `packaging/` — container and Helm assets
   - `templates/` — UI templates
5. **Clear roadmap and phase notes** — Progress is tracked in `docs/PHASE*-NOTES.md`.

## Recommended future improvements

- Move core Python modules under a `quantumagility/` package (requires import updates).
- Consolidate Dockerfiles where possible.
- Add a top-level `Makefile` or `justfile` for common tasks.
- Enable branch protection and required reviews on `main`.
- Add automated dependency updates (Dependabot).

These changes keep the repository understandable while preserving all existing functionality and the evidence-first model.
