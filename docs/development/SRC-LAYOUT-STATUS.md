# Src-Layout Migration Status

## Current state
- `src/quantumagility/` package directory exists with `__init__.py` and `py.typed`.
- Most core modules (`scanner.py`, `assessment.py`, `agility.py`, etc.) still live at the repository root.
- Imports and Dockerfiles still reference the flat layout.

## Immediate next steps
1. Move core modules into `src/quantumagility/` in batches.
2. Update internal imports to `from quantumagility.xxx import ...` or relative imports.
3. Update Dockerfile COPY instructions and entry points.
4. Make mypy blocking in CI once the package is importable.
5. Verify `pip install -e .` and the test suite.

## Batch plan
- Batch 1: scanner.py, assessment.py, agility.py, policy.py
- Batch 2: fleet_store.py, software_cbom.py, protocols.py, drift.py, concurrency.py
- Batch 3: attestation.py, remediation.py, ai_analysis.py, full_cbom.py, tenancy.py, monitoring.py
- Batch 4: Cleanup root copies and update Dockerfiles

This document tracks progress toward a commercial-grade package layout.
