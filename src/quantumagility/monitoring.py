"""Continuous monitoring improvements and simple anomaly detection.

Evidence-first. Flags deviations from historical baselines without claiming failure.

Moved from repository root into the installable package.
"""
from typing import Any, Dict, List, Optional

def detect_anomalies(history: List[dict], current: dict) -> List[dict]:
    """Compare current inventory fingerprint or asset count against recent history."""
    anomalies = []
    if not history:
        return anomalies
    recent_counts = [len(h.get("cryptographic_assets", [])) for h in history[-5:]]
    avg = sum(recent_counts) / len(recent_counts) if recent_counts else 0
    current_count = len(current.get("cryptographic_assets", []))
    if avg and abs(current_count - avg) / avg > 0.3:
        anomalies.append({
            "type": "asset_count_deviation",
            "current": current_count,
            "recent_average": round(avg, 1),
            "severity": "informational"
        })
    return anomalies

def monitoring_tick(endpoint_id: str, history: List[dict], current: dict) -> dict:
    """Single monitoring cycle result."""
    return {
        "schema": "qa-monitoring-0.1",
        "endpoint": endpoint_id,
        "anomalies": detect_anomalies(history, current),
        "scope": "Observational anomaly flags; not an alert SLA"
    }
