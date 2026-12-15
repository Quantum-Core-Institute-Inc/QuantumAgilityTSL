"""Playbook automation helper.

Assists with collecting evidence before and after migration steps.
Does not perform configuration changes.
"""
from typing import Any, Dict, Optional
from datetime import datetime, timezone

def start_playbook(name: str, endpoint: str) -> dict:
    """Begin a playbook execution record."""
    return {
        "schema": "qa-playbook-run-0.1",
        "name": name,
        "endpoint": endpoint,
        "started_at": datetime.now(timezone.utc).isoformat(),
        "steps": [],
        "status": "in-progress"
    }

def record_step(run: dict, step_name: str, evidence: Optional[dict] = None, success: Optional[bool] = None) -> dict:
    """Append an evidence-bearing step to a playbook run."""
    run["steps"].append({
        "name": step_name,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "success": success,
        "evidence": evidence or {}
    })
    return run

def finish_playbook(run: dict, success: bool) -> dict:
    """Mark a playbook run complete."""
    run["status"] = "completed" if success else "failed"
    run["finished_at"] = datetime.now(timezone.utc).isoformat()
    return run
