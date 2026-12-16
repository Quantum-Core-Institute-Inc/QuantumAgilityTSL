# Commercial-Grade File Structure

Recommended layout for distributing QuantumAgilityTSL as a professional package.

## Target structure

```
quantumagilitytsl/
├── pyproject.toml          # Packaging metadata
├── README.md
├── LICENSE
├── NOTICE
├── quantumagility/         # Installable Python package
│   ├── __init__.py
│   ├── scanner.py
│   ├── assessment.py
│   ├── agility.py
│   ├── policy.py
│   ├── drift.py
│   ├── cbom.py
│   └── ...
├── adapters/               # External connectors
├── probes/                 # Protocol probes
├── playbooks/              # Migration guidance
├── docs/                   # Documentation
├── packaging/              # Container & Helm
├── tests/                  # Test suite
└── examples/               # Example configs
```

## Current status

- `pyproject.toml` and `quantumagility/__init__.py` have been added as the foundation.
- Core modules remain at the repository root for compatibility.
- Moving modules into the package requires updating imports and is recommended for the next major version.

## Benefits of the package layout

- Installable via `pip install .`
- Clear public API surface
- Easier dependency management
- Standard structure expected by commercial and open-source consumers
- Better support for entry points and console scripts

This structure aligns with Python packaging best practices (PEP 621) and is suitable for distribution.
