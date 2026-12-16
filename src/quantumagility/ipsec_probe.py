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
    if target != "127.0.0.1" or port != 500:
        return _result(
            target, port, status="unknown", note="fixture requires 127.0.0.1:500"
        )

    try:
        proc = subprocess.run(
            ["swanctl", "--list-sas", "--ike", "lab-hybrid", "--pretty"],
            capture_output=True,
            text=True,
            timeout=8,
        )
        if proc.returncode:
            return _result(
                target,
                port,
                status="unknown",
                evidence={"swanctl_exit": proc.returncode},
            )
        sas = _parse_fixture_sas(proc.stdout)
    except FileNotFoundError:
        return _result(
            target,
            port,
            status="unknown",
            note="swanctl not found; lab fixture not running",
        )
    except subprocess.TimeoutExpired:
        return _result(target, port, status="unknown", note="swanctl timed out")
    except ValueError:
        return _result(target, port, status="unknown", note="invalid swanctl output")

    classical_names = {
        "CURVE_25519": "X25519",
        "ECP_256": "ECP-256",
        "ECP_384": "ECP-384",
    }
    additional_names = {f"ML_KEM_{size}": f"ML-KEM-{size}" for size in (512, 768, 1024)}
    candidate = None
    for sa in sas:
        if not all(
            sa.get(key) == value
            for key, value in {
                "version": "2",
                "state": "ESTABLISHED",
                "initiator": "yes",
                "local-host": "127.0.0.1",
                "local-id": "lab-initiator",
                "remote-host": target,
                "remote-port": str(port),
                "remote-id": "lab-responder",
            }.items()
        ):
            continue
        classical = classical_names.get(sa.get("dh-group", ""))
        additional = list(
            dict.fromkeys(
                additional_names[sa[key]]
                for key in (f"ake{i}" for i in range(1, 8))
                if key in sa and sa[key] in additional_names
            )
        )
        candidate = (sa, classical, additional)
        if classical and additional:
            break

    if candidate is None:
        return _result(
            target, port, status="handshake_failed", hybrid_kex="not_observed"
        )
    sa, classical, additional = candidate
    hybrid = bool(classical and additional)
    return _result(
        target,
        port,
        status="verified" if hybrid else "handshake_failed",
        classical_ke=classical,
        additional_ke=additional,
        hybrid_kex="observed" if hybrid else "not_observed",
        evidence={"swanctl_exit": proc.returncode, "sa": sa},
    )


def _parse_fixture_sas(output: str) -> list[dict[str, str]]:
    """Extract IKE-level fields from pretty-printed VICI list-sa events."""
    sections: list[str] = []
    sas: list[dict[str, str]] = []
    sa: dict[str, str] | None = None
    in_list = False
    reply_seen = False
    for raw_line in output.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if in_list:
            if line == "]":
                in_list = False
            continue
        if line.endswith(" {"):
            sections.append(line[:-2])
            if len(sections) == 1:
                if reply_seen or sections[0] not in ("list-sa event", "list-sas reply"):
                    raise ValueError("invalid swanctl event")
                if sections[0] == "list-sas reply":
                    reply_seen = True
            if sections == ["list-sa event", "lab-hybrid"]:
                sa = {}
        elif line == "}":
            if not sections:
                raise ValueError("unbalanced swanctl output")
            if sections == ["list-sa event", "lab-hybrid"] and sa is not None:
                sas.append(sa)
                sa = None
            sections.pop()
        elif " = " in line and sections:
            key, value = line.split(" = ", 1)
            if value == "[":
                in_list = True
            elif sections == ["list-sa event", "lab-hybrid"] and sa is not None:
                if key in sa:
                    raise ValueError("duplicate IKE field")
                sa[key] = value
        else:
            raise ValueError("invalid swanctl output")
    if sections or in_list or not reply_seen:
        raise ValueError("incomplete swanctl output")
    return sas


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
