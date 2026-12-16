# Recommended Package Structure

Core modules currently live at the repository root for compatibility with existing imports and tests.

## Target long-term layout

```
quantumagility/
├── __init__.py
├── scanner.py
├── assessment.py
├── agility.py
├── policy.py
├── drift.py
├── cbom.py
└── ...
```

## Migration notes
- Moving files requires updating all internal imports and test paths.
- A compatibility shim (`from quantumagility.scanner import ...`) can be added during transition.
- This is recommended for a future major version, not a breaking change in the current foundations release.

## Current status
Acceptable for the v0.1.0-qci foundations release. Package refactoring can be scheduled as a dedicated effort.
