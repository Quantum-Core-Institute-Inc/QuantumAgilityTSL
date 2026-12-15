"""Full cryptographic bill of materials with provenance.

Merges endpoint, software, and infrastructure observations with source attribution.
Evidence-first; does not claim completeness.
"""
from typing import Any, Dict, List, Optional
import hashlib
from evidence_bundle import canonical

def build_full_cbom(endpoint_inventory: dict,
                    software_assets: Optional[List[dict]] = None,
                    infrastructure_assets: Optional[List[dict]] = None) -> dict:
    """Combine multiple observation sources into a provenance-aware CBOM."""
    components = []
    sources = ["endpoint"]
    for a in endpoint_inventory.get("cryptographic_assets", []):
        components.append({**a, "provenance": "endpoint"})
    if software_assets:
        sources.append("software")
        for a in software_assets:
            components.append({**a, "provenance": a.get("source", "software")})
    if infrastructure_assets:
        sources.append("infrastructure")
        for a in infrastructure_assets:
            components.append({**a, "provenance": "infrastructure"})
    return {
        "schema": "qa-full-cbom-0.1",
        "components": components,
        "sources": sources,
        "provenance_digest": hashlib.sha256(canonical(components)).hexdigest(),
        "scope": "Combined observations with provenance; not a complete system inventory"
    }
