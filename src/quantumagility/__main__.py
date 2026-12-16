"""Package CLI entry point.

Allows `python -m quantumagility` and the `quantumagility` console script.
Dispatches version, scan, and assess subcommands.
"""
import argparse
import sys
from quantumagility import __version__

def cmd_version(_args: argparse.Namespace) -> int:
    print(__version__)
    return 0

def cmd_scan(args: argparse.Namespace) -> int:
    """Dispatch to the TLS/SSH scanner."""
    try:
        from quantumagility.scanner import main as scanner_main
    except ImportError:
        print("scanner module not available in the package yet", file=sys.stderr)
        return 2
    # Pass remaining arguments through to the scanner
    sys.argv = ["scanner"] + args.scanner_args
    return scanner_main() if callable(scanner_main) else 0

def cmd_assess(args: argparse.Namespace) -> int:
    """Dispatch to the assessment module."""
    try:
        from quantumagility.assessment import main as assess_main
    except ImportError:
        print("assessment module not available in the package yet", file=sys.stderr)
        return 2
    sys.argv = ["assessment"] + args.assess_args
    return assess_main() if callable(assess_main) else 0

def main() -> int:
    parser = argparse.ArgumentParser(
        prog="quantumagility",
        description="QuantumAgilityTSL — evidence-first cryptographic agility platform",
    )
    parser.add_argument("--version", "-V", action="store_true", help="Print version and exit")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("version", help="Print package version")

    scan = sub.add_parser("scan", help="Run TLS or SSH observation")
    scan.add_argument("scanner_args", nargs=argparse.REMAINDER, help="Arguments passed to the scanner")

    assess = sub.add_parser("assess", help="Score an observation report")
    assess.add_argument("assess_args", nargs=argparse.REMAINDER, help="Arguments passed to assessment")

    args = parser.parse_args()

    if args.version or args.command == "version":
        return cmd_version(args)
    if args.command == "scan":
        return cmd_scan(args)
    if args.command == "assess":
        return cmd_assess(args)

    parser.print_help()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
