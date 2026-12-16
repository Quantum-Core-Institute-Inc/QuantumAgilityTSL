"""Compatibility shim — imports from the package location.

This file will be removed once all callers and Dockerfiles are updated.
"""
from quantumagility.assessment import *  # noqa: F401, F403

if __name__ == "__main__":
    main()
