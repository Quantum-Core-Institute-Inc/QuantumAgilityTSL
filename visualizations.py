"""Visualization data helpers for the modern dashboard.

Prepares Chart.js-compatible datasets from observational results.
Evidence-first; missing data produces empty series.
"""
from typing import Any, Dict, List, Optional

def inventory_distribution(inventory: dict) -> dict:
    """Asset kind distribution for a pie/bar chart."""
    counts: Dict[str, int] = {}
    for a in inventory.get("cryptographic_assets", []):
        kind = a.get("kind", "unknown")
        counts[kind] = counts.get(kind, 0) + 1
    return {
        "labels": list(counts.keys()),
        "datasets": [{"data": list(counts.values()), "label": "Assets"}]
    }

def agility_trend(scores: List[dict]) -> dict:
    """Simple trend of score_on_measured values."""
    labels = [s.get("timestamp", str(i)) for i, s in enumerate(scores)]
    data = [s.get("score_on_measured") for s in scores]
    return {
        "labels": labels,
        "datasets": [{"data": data, "label": "Agility Score"}]
    }
