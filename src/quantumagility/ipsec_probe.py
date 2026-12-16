"""IPsec / IKEv2 hybrid key exchange observation.

Evidence-first. Active probes require explicit authorization.
RFC 9370 multiple key exchanges; ML-KEM as additional KE.
"""

import subprocess
from typing import Any

SCHEMA = "qa-ipsec-probe-0.1"


def ipsec_scan(
    target: str,
    port: int = 500,
    *,
    authorized: bool = False,
    lab_fixture: bool = False,
) -> dict[str, Any]:
    """Attempt an authorized IKEv2 negotiation and record hybrid KE evidence.

    When lab_fixture=True the function expects a local strongSwan fixture
    (see docs/development/IPSEC-LAB-FIXTURE.md) and parses its swanctl status.
    """
    if not authorized:
        return _result(
            target,
            port,
            status="not_authorized",
            note="probe requires explicit authorization",
        )

    if lab_fixture:
        return _probe_lab_fixture(target, port)

    return _result(
        target,
        port,
        status="not_implemented",
        note="active negotiation pending; use lab_fixture=True for testing",
    )


def _probe_lab_fixture(target: str, port: int) -> dict[str, Any]:
    """Read evidence from a local strongSwan lab fixture via swanctl."""
    try:
        proc = subprocess.run(
            ["swanctl", "--list-sas", "--raw"],
            capture_output=True,
            text=True,
            timeout=8,
        )
        output = proc.stdout + proc.stderr
        hybrid = "mlkem" in output.lower() or "ke1_" in output.lower()
        classical = any(g in output.lower() for g in ("x25519", "ecp256", "ecp384"))
        additional: list[str] = []
        if "mlkem768" in output.lower():
            additional.append("ML-KEM-768")
        if "mlkem1024" in output.lower():
            additional.append("ML-KEM-1024")

        return _result(
            target,
            port,
            status="verified" if hybrid else "handshake_failed",
            classical_ke="X25519" if classical else None,
            additional_ke=additional,
            hybrid_kex="observed" if hybrid else "not_observed",
            fragmentation="unknown",
            evidence={"swanctl_exit": proc.returncode, "output": output[:2000]},
        )
    except FileNotFoundError:
        return _result(
            target,
            port,
            status="unknown",
            note="swanctl not found; lab fixture not running",
        )
    except subprocess.TimeoutExpired:
        return _result(target, port, status="unknown", note="swanctl timed out")


def _result(
    target: str,
    port: int,
    *,
    status: str,
    classical_ke: str | None = None,
    additional_ke: list[str] | None = None,
    hybrid_kex: str = "unknown",
    fragmentation: str = "unknown",
    note: str | None = None,
    evidence: dict | None = None,
) -> dict[str, Any]:
    return {
        "schema": SCHEMA,
        "protocol": "ipsec",
        "target": target,
        "port": port,
        "status": status,
        "classical_ke": classical_ke,
        "additional_ke": additional_ke or [],
        "hybrid_kex": hybrid_kex,
        "fragmentation": fragmentation,
        "evidence": evidence or ({"note": note} if note else {}),
    }
