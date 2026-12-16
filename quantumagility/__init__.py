"""Standalone QuantumAgility API."""
from pathlib import Path

_src_package = Path(__file__).resolve().parent.parent / "src" / "quantumagility"
if _src_package.is_dir():
    __path__.append(str(_src_package))

__version__ = "1.0.0"
