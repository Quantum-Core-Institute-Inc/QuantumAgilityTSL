"""Expanded provenance tracking across observation sources.

Evidence-first attribution of where each cryptographic observation originated.
"""
from typing import Any, Dict, List

def add_provenance(assets: List[dict], source: str, method: str) -> List[dict]:
    """Attach provenance metadata to a list of assets."""
    enriched = []
    for a in assets:
        enriched.append({
            **a,
            "provenance": a.get("provenance", {
                "source": a.get("source", source),
                "method": method,
                "confidence": a.get("observation", "observed")
            })
        })
    return enriched

def merge_with_provenance(endpoint: List[dict], software: List[dict], infra: List[dict]) -> dict:
    """Merge multiple sources while preserving provenance."""
    all_assets = (
        add_provenance(endpoint, "endpoint", "scanner") +
        add_provenance(software, "software", "external-cbom") +
        add_provenance(infra, "infrastructure", "kms-observer")
    )
    return {
        "schema": "qa-provenance-cbom-0.1",
        "assets": all_assets,
        "sources": [
            source for source, assets in (
                ("endpoint", endpoint),
                ("software", software),
                ("infrastructure", infra),
            ) if assets
        ],
        "scope": "Provenance-aware merge; not a complete inventory"
    }
