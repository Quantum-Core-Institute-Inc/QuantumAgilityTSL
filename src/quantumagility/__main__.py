"""Package CLI with full argument parsing and input validation.

Supports version, scan, and assess subcommands with explicit options.
"""
import argparse
import os
import re
import sys
from quantumagility import __version__

HOST_RE = re.compile(r"^[A-Za-z0-9._:-]+$")

def validate_target(value: str) -> str:
    if not value or len(value) > 253 or not HOST_RE.match(value):
        raise argparse.ArgumentTypeError("invalid target (hostname or IP)")
    return value

def validate_port(value: str) -> int:
    try:
        port = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("port must be an integer") from None
    if not 1 <= port <= 65535:
        raise argparse.ArgumentTypeError("port must be between 1 and 65535")
    return port

def validate_report(value: str) -> str:
    if not value or not os.path.isfile(value):
        raise argparse.ArgumentTypeError(f"report file not found: {value}")
    if not value.endswith(".json"):
        raise argparse.ArgumentTypeError("report must be a .json file")
    return value

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="quantumagility",
        description="QuantumAgilityTSL — evidence-first cryptographic agility platform",
    )
    parser.add_argument("--version", "-V", action="store_true", help="Print version and exit")
    sub = parser.add_subparsers(dest="command", required=False)

    sub.add_parser("version", help="Print package version")

    scan = sub.add_parser("scan", help="Run TLS or SSH observation")
    scan.add_argument("--protocol", choices=["tls", "ssh"], default="tls", help="Protocol to observe")
    scan.add_argument("--target", required=True, type=validate_target, help="Hostname or IP to scan")
    scan.add_argument("--port", type=validate_port, help="Port (default: 443 for TLS, 22 for SSH)")
    scan.add_argument("--authorized", action="store_true", help="Confirm the scan is authorized")
    scan.add_argument("--json", action="store_true", help="Emit JSON evidence")

    assess = sub.add_parser("assess", help="Score an observation report")
    assess.add_argument("report", type=validate_report, help="Path to a JSON observation report")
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
