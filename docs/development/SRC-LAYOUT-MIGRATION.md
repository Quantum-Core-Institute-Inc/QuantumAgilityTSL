# Src-Layout Migration Plan

Concrete plan to move QuantumAgilityTSL to a commercial-grade `src/` layout.

## Goal

```
.
├── pyproject.toml
├── src/
│   └── quantumagility/
│       ├── __init__.py
│       ├── py.typed          # PEP 561 marker (added)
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

## Phase 1 — Preparation

- [x] Document the plan.
- [x] Update `pyproject.toml` for src layout.
- [x] Create `src/quantumagility/__init__.py`.
- [x] Add `src/quantumagility/py.typed` (PEP 561 marker so type checkers use inline annotations).

## Phase 2 — Module move (in progress)

### Batch 1 (started)
- scanner.py
- assessment.py
- agility.py
- policy.py

### Batch 2
- fleet_store.py
- software_cbom.py
- protocols.py
- drift.py
- concurrency.py

### Batch 3
- attestation.py
- remediation.py
- ai_analysis.py
- full_cbom.py
- tenancy.py
- monitoring.py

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
- Make mypy blocking in CI.

## Packaging notes

- The empty `py.typed` file (PEP 561) signals that the package ships type information. Modern build backends include it automatically. Prefer inline annotations over separate stub files for this project.
- Mypy plugin guidance: see [MYPY-PLUGINS.md](MYPY-PLUGINS.md). No plugins are required for the current core modules.

## Risks & Mitigations

| Risk | Mitigation |
|------|------------|
| Broken imports | Do the move in small batches; keep temporary compatibility shims |
| Test failures | Run the full test suite after each batch |
| Docker build breaks | Update COPY paths in the same PR as the move |

## Recommendation

Execute Phase 2 in focused batches. This PR starts Batch 1. The src layout plus PEP 561 marker is the recommended structure for a distributable, type-aware package.
