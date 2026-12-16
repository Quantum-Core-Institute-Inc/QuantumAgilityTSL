"""IPsec / IKEv2 hybrid key exchange observation (skeleton).

Evidence-first. Active probes require explicit authorization.
RFC 9370 multiple key exchanges; ML-KEM as additional KE.
"""

from typing import Any, Dict, Optional

SCHEMA = "qa-ipsec-probe-0.1"


def ipsec_scan(
    target: str, port: int = 500, *, authorized: bool = False
) -> Dict[str, Any]:
    """Attempt an authorized IKEv2 negotiation and record hybrid KE evidence.

    Currently a skeleton. Full implementation will:
    - Initiate IKE_SA_INIT with classical + ADDKE proposal
    - Observe IKE_INTERMEDIATE (if offered)
    - Record negotiated classical KE, additional ML-KEM KE, and fragmentation
    - Return evidence-first status (observed / not_observed / unknown)
    """
    if not authorized:
        return {
            "schema": SCHEMA,
            "protocol": "ipsec",
            "target": target,
            "port": port,
            "status": "not_authorized",
            "classical_ke": None,
            "additional_ke": [],
            "hybrid_kex": "unknown",
            "fragmentation": "unknown",
            "evidence": {"note": "probe requires explicit authorization"},
        }

    # Placeholder until lab fixture and packet parsing are implemented
    return {
        "schema": SCHEMA,
        "protocol": "ipsec",
        "target": target,
        "port": port,
        "status": "not_implemented",
        "classical_ke": None,
        "additional_ke": [],
        "hybrid_kex": "unknown",
        "fragmentation": "unknown",
        "evidence": {"note": "skeleton only; lab fixture required"},
    }
