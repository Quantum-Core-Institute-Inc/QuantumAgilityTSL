"""Measured agility drill helper.

Records success, timing, and evidence for hybrid enablement and rollback.
Evidence-first; does not perform the actual configuration change.
"""
from typing import Any, Dict, Optional
from datetime import datetime, timezone

def record_drill(name: str, hybrid_success: Optional[bool] = None,
                 rollback_success: Optional[bool] = None,
                 duration_seconds: Optional[float] = None,
                 evidence: Optional[dict] = None) -> dict:
    """Record the outcome of a controlled migration or rollback drill."""
    return {
        "schema": "qa-drill-0.1",
        "name": name,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "hybrid_success": hybrid_success,
        "rollback_success": rollback_success,
        "duration_seconds": duration_seconds,
        "evidence": evidence or {},
        "scope": "Measured drill result; not a production SLA"
    }

def summarize(drills: list) -> dict:
    """Summarize a collection of drill records."""
    total = len(drills)
    hybrid_ok = sum(1 for d in drills if d.get("hybrid_success") is True)
    rollback_ok = sum(1 for d in drills if d.get("rollback_success") is True)
    return {
        "total": total,
        "hybrid_success_rate": hybrid_ok / total if total else None,
        "rollback_success_rate": rollback_ok / total if total else None,
        "scope": "Observational summary of supplied drill records"
    }
