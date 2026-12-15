"""Dashboard data scaffold for multi-dimensional agility scores and drill summaries.

Evidence-first preparation only.
"""
from typing import Any, Dict, Optional
from agility import multi_dimensional
from drills import summarize

def prepare_agility_view(report: dict, config_evidence: Optional[dict] = None,
                         dependency_inventory: Optional[dict] = None,
                         drills: Optional[list] = None) -> dict:
    """Prepare a combined agility payload for dashboard display."""
    drill_results = None
    if drills:
        summary = summarize(drills)
        drill_results = {
            "hybrid_success": summary.get("hybrid_success_rate", 0) >= 0.8 if summary.get("hybrid_success_rate") is not None else None,
            "rollback_success": summary.get("rollback_success_rate", 0) >= 0.8 if summary.get("rollback_success_rate") is not None else None
        }
    score = multi_dimensional(report, config_evidence, dependency_inventory, drill_results)
    return {
        "schema": "qa-agility-dashboard-0.1",
        "score": score,
        "drill_summary": summarize(drills) if drills else None,
        "scope": "Observational agility summary for dashboard"
    }
