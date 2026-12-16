"""Compatibility shim — imports from the package location.

This file will be removed once all callers and Dockerfiles are updated.
"""
try:
    from quantumagility.agility import *  # noqa: F401, F403
except ModuleNotFoundError as exc:
    if exc.name != "quantumagility.agility":
        raise
    from src.quantumagility.agility import *  # noqa: F401, F403
