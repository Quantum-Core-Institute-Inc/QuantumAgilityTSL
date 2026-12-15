"""Fleet-scale cryptographic inventory drift detection foundation.

Compares successive observations of the same endpoint and reports differences.
Evidence-first: absence of a previous observation is not an error.
"""
from typing import Any, Dict, List, Optional
import hashlib
from evidence_bundle import canonical

SCHEMA = "qa-drift-0.1"

def _fingerprint(inventory: dict) -> str:
    """Stable fingerprint of the cryptographic assets and key identity fields."""
    assets = sorted(
        (a.get("kind"), a.get("algorithm"), tuple(sorted(a.get("observations", []))))
        for a in inventory.get("cryptographic_assets", [])
    )
    identity = inventory.get("identity", {})
    key_fields = {
        "trust_verified": identity.get("trust_verified"),
        "public_key_bits": identity.get("inventory", {}).get("public_key_bits"),
        "signature_algorithm": identity.get("inventory", {}).get("signature_algorithm"),
        "host_key_fingerprint": identity.get("host_key_fingerprint"),
    }
    return hashlib.sha256(canonical([assets, key_fields])).hexdigest()

def detect(previous: Optional[dict], current: dict) -> dict:
    """Detect drift between two CBOM-style inventories for the same endpoint.

    Returns a structured difference report. If no previous inventory is supplied,
    the result is marked as baseline.
    """
    if not current:
        raise ValueError("current inventory required")
    curr_fp = _fingerprint(current)
    if previous is None:
        return {
            "schema": SCHEMA,
            "status": "baseline",
            "fingerprint": curr_fp,
            "changes": [],
            "scope": "No prior observation; baseline established"
        }
    prev_fp = _fingerprint(previous)
    changes: List[Dict[str, Any]] = []
    if prev_fp != curr_fp:
        # Simple asset set comparison
        prev_assets = {(a.get("kind"), a.get("algorithm")) for a in previous.get("cryptographic_assets", [])}
        curr_assets = {(a.get("kind"), a.get("algorithm")) for a in current.get("cryptographic_assets", [])}
        added = curr_assets - prev_assets
        removed = prev_assets - curr_assets
        for kind, alg in sorted(added):
            changes.append({"type": "asset_added", "kind": kind, "algorithm": alg})
        for kind, alg in sorted(removed):
            changes.append({"type": "asset_removed", "kind": kind, "algorithm": alg})
        # Identity field changes
        prev_id = previous.get("identity", {})
        curr_id = current.get("identity", {})
        for field, before, after in (
            ("trust_verified", prev_id.get("trust_verified"), curr_id.get("trust_verified")),
            ("public_key_bits", prev_id.get("inventory", {}).get("public_key_bits"), curr_id.get("inventory", {}).get("public_key_bits")),
            ("signature_algorithm", prev_id.get("inventory", {}).get("signature_algorithm"), curr_id.get("inventory", {}).get("signature_algorithm")),
            ("host_key_fingerprint", prev_id.get("host_key_fingerprint"), curr_id.get("host_key_fingerprint")),
        ):
            if before != after:
                changes.append({"type": "identity_changed", "field": field,
                                "previous": before, "current": after})
    return {
        "schema": SCHEMA,
        "status": "drift" if changes else "stable",
        "previous_fingerprint": prev_fp,
        "current_fingerprint": curr_fp,
        "changes": changes,
        "scope": "Endpoint inventory comparison; not a complete system audit"
    }
