# Src layout cleanup

## Goal
Remove temporary root shims, standardize Dockerfiles on the package layout, and switch entry points.

## Remaining work
- [ ] Replace root shims (`scanner.py`, `assessment.py`, `agility.py`, etc.) with package imports or remove them after callers are updated.
- [ ] Update all Dockerfiles to copy only `src/quantumagility/` for application code.
- [ ] Add console scripts or `python -m quantumagility` entry points in `pyproject.toml`.
- [ ] Make mypy blocking in CI once the layout is stable.

## Verification
- `pip install -e .` succeeds
- `python -c "import quantumagility"` succeeds
- Docker `test` and `runtime` targets build
- Existing unit tests pass against the installed package
