"""Package CLI entry point.

Allows `python -m quantumagility` and the `quantumagility` console script.
"""
import sys
from quantumagility import __version__

def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] in ("--version", "-V"):
        print(__version__)
        return 0
    print(f"QuantumAgilityTSL {__version__}")
    print("Evidence-first cryptographic agility platform.")
    print("Use the scanner, assessment, or dashboard modules for specific tasks.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
