"""Software / application-level CBOM integration foundation.

Merges endpoint observations with external software cryptographic inventory
(e.g., from source scanners or dependency analysis) while remaining evidence-first.

Moved from repository root into the installable package.
"""
from typing import Any, Dict, List, Optional
import hashlib
from quantumagility.evidence_bundle import canonical

SCHEMA = "qa-software-cbom-0.1"

def merge(endpoint_inventory: dict, software_assets: Optional[List[dict]] = None) -> dict:
    """Merge an endpoint CBOM inventory with optional software-level cryptographic assets.

    software_assets example item:
    {
      "kind": "library-algorithm",
      "algorithm": "ML-KEM-768",
      "source": "qci-pqc-scanner",
      "observation": "detected-in-dependency"
    }
    """
    if not endpoint_inventory:
        raise ValueError("endpoint inventory required")
    assets = list(endpoint_inventory.get("cryptographic_assets", []))
    sources = ["endpoint"]
    if software_assets:
        sources.append("software")
        for sa in software_assets:
            kind = sa.get("kind", "software-algorithm")
            alg = sa.get("algorithm")
            if not alg:
                continue
            assets.append({
                "id": hashlib.sha256(canonical([kind, alg, sa.get("source")])).hexdigest(),
                "kind": kind,
                "algorithm": alg,
                "observations": [sa.get("observation", "software-observed")],
                "source": sa.get("source", "external"),
                "hybrid_kex": None
            })
    return {
        "schema": SCHEMA,
        "endpoint": endpoint_inventory.get("endpoint"),
        "cryptographic_assets": assets,
        "identity": endpoint_inventory.get("identity"),
        "sources": sources,
        "coverage": {
            "endpoint_algorithms": endpoint_inventory.get("coverage", {}).get("endpoint_algorithms", "observed-only"),
            "software_dependencies": "partial" if software_assets else "not-assessed",
            "private_keys": "not-collected"
        },
        "scope": "Combined endpoint and software observations; not a complete system inventory"
    }
