"""Package CLI with full argument parsing.

Supports version, scan, and assess subcommands with explicit options.
"""
import argparse
import sys
from quantumagility import __version__

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="quantumagility",
        description="QuantumAgilityTSL — evidence-first cryptographic agility platform",
    )
    parser.add_argument("--version", "-V", action="store_true", help="Print version and exit")
    sub = parser.add_subparsers(dest="command", required=False)

    # version
    sub.add_parser("version", help="Print package version")

    # scan
    scan = sub.add_parser("scan", help="Run TLS or SSH observation")
    scan.add_argument("--protocol", choices=["tls", "ssh"], default="tls", help="Protocol to observe")
    scan.add_argument("--target", required=True, help="Hostname or IP to scan")
    scan.add_argument("--port", type=int, help="Port (default: 443 for TLS, 22 for SSH)")
    scan.add_argument("--authorized", action="store_true", help="Confirm the scan is authorized")
    scan.add_argument("--json", action="store_true", help="Emit JSON evidence")

    # assess
    assess = sub.add_parser("assess", help="Score an observation report")
    assess.add_argument("report", help="Path to a JSON observation report")
    assess.add_argument("--json", action="store_true", help="Emit JSON score")

    return parser

def cmd_version(_args: argparse.Namespace) -> int:
    print(__version__)
    return 0

def cmd_scan(args: argparse.Namespace) -> int:
    if not args.authorized:
        print("error: --authorized is required for active scanning", file=sys.stderr)
        return 2
    port = args.port or (443 if args.protocol == "tls" else 22)
    print(f"scanning {args.protocol}://{args.target}:{port} (authorized)")
    # Full scanner dispatch will be wired once the package scanner is stable
    print("scanner dispatch not yet wired; use the module directly for now")
    return 0

def cmd_assess(args: argparse.Namespace) -> int:
    print(f"assessing report: {args.report}")
    print("assessment dispatch not yet wired; use the module directly for now")
    return 0

def main() -> int:
    parser = build_parser()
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
