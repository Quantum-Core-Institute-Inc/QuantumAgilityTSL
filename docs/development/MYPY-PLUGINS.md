# Mypy Plugin Guidance

Guidance for using mypy plugins with QuantumAgilityTSL.

## Current status

The core scanner, assessment, and agility modules do not currently require mypy plugins. The baseline configuration in `pyproject.toml` is sufficient.

## When to add plugins

Add a plugin only when the corresponding library is introduced into the type-checked package.

| Library | Plugin | Enable when |
|---------|--------|-------------|
| Pydantic | `pydantic.mypy` | Models are used for APIs, config, or validation |
| Django | `mypy_django_plugin.main` (django-stubs) | Type-checking expands to the dashboard / web layer |
| SQLAlchemy | sqlalchemy stubs / plugin | ORM models are added |

## Example configuration

```toml
[tool.mypy]
plugins = ["pydantic.mypy"]

[tool.pydantic-mypy]
init_forbid_extra = true
init_typed = true
```

## Recommendation

- Keep the current config without plugins.
- Prefer inline annotations (supported by the `py.typed` marker).
- Revisit this document when Pydantic, Django models, or an ORM enter the core package.

See also [SRC-LAYOUT-MIGRATION.md](SRC-LAYOUT-MIGRATION.md) for the overall packaging plan.
