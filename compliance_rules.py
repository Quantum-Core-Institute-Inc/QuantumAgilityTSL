"""Deeper compliance rule sets for cryptographic observations.

Evidence-first mappings and simple checks against published guidance.
Not a certification.
"""
from typing import Any, Dict, List

RULES = {
    "nist-pqc-preferred": {
        "description": "Prefer NIST-standardized PQC algorithms where observed",
        "preferred": ["ml-kem", "ml-dsa", "slh-dsa"]
    },
    "cnsa-2-hybrid-transitional": {
        "description": "CNSA 2.0 transitional hybrid key establishment",
        "preferred_hybrid": True
    }
}

def evaluate_rules(inventory: dict) -> List[dict]:
    """Apply deeper compliance rules to a CBOM-style inventory."""
    results = []
    assets = inventory.get("cryptographic_assets", [])
    algos = [a.get("algorithm", "").lower() for a in assets]
    hybrid_present = any("mlkem" in a or "ml-kem" in a for a in algos)
    results.append({
        "rule": "nist-pqc-preferred",
        "status": "observed" if hybrid_present else "unknown",
        "evidence": {"hybrid_present": hybrid_present}
    })
    results.append({
        "rule": "cnsa-2-hybrid-transitional",
        "status": "pass" if hybrid_present else "unknown",
        "evidence": {"hybrid_present": hybrid_present}
    })
    return results
