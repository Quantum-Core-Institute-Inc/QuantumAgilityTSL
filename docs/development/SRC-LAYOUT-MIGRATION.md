# Src-Layout Migration Plan

Concrete plan to move QuantumAgilityTSL to a commercial-grade `src/` layout.

## Goal

```
.
├── pyproject.toml
├── src/
│   └── quantumagility/
│       ├── __init__.py
│       ├── scanner.py
│       ├── assessment.py
│       ├── agility.py
│       ├── policy.py
│       ├── drift.py
│       ├── cbom.py
│       └── ...
├── tests/
├── docs/
├── adapters/
├── probes/
└── packaging/
```

## Phase 1 — Preparation (this PR)

- [x] Document the plan.
- [ ] Update `pyproject.toml` to use setuptools package discovery with `src` layout.
- [ ] Create `src/quantumagility/__init__.py`.
- [ ] Add compatibility shims at the root (optional, temporary).

## Phase 2 — Module move

Move these core modules into `src/quantumagility/`:

- scanner.py, assessment.py, agility.py, policy.py, drift.py
- fleet_store.py, software_cbom.py, protocols.py
- attestation.py, remediation.py, ai_analysis.py, full_cbom.py
- tenancy.py, monitoring.py, concurrency.py, etc.

Update all internal imports from `import scanner` to `from quantumagility.scanner import ...` or relative imports.

## Phase 3 — Tests and entry points

- Update test imports.
- Ensure `python -m quantumagility` or console scripts work.
- Verify `pip install -e .` succeeds and tests pass against the installed package.

## Phase 4 — Cleanup

- Remove root-level copies of moved modules.
- Update Dockerfile COPY instructions.
- Update documentation references.

## Risks & Mitigations

| Risk | Mitigation |
|------|------------|
| Broken imports | Do the move in small batches; keep temporary compatibility shims |
| Test failures | Run the full test suite after each batch |
| Docker build breaks | Update COPY paths in the same PR as the move |

## Recommendation

Execute Phase 2 in one or more focused PRs after this plan is reviewed. The src layout is the recommended structure for a distributable package.
