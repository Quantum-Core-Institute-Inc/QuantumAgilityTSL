# Package install reliability

## Goal
`pip install quantumagilitytsl` (or `pip install -e .`) succeeds and imports cleanly.

## Checklist
- [ ] Remove or update remaining root shims so they do not shadow the package
- [ ] Confirm `src/quantumagility` is the sole package root
- [ ] Add console scripts if CLI entry points are required
- [ ] Verify Dockerfiles copy only the package for application code
- [ ] Add a CI job that installs the package and runs a smoke import

## Verification
```bash
pip install -e .
python -c "import quantumagility; print(quantumagility.__version__)"
```
