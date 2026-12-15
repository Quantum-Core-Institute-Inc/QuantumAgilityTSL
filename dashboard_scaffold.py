"""Scaffold for dashboard views that surface policy results, drift, and enriched inventory.

Evidence-first data preparation only. No UI rendering is performed here.
"""
from typing import Any, Dict, List, Optional

def prepare_inventory_view(inventory: dict) -> dict:
    """Prepare a simplified inventory summary for dashboard display."""
    assets = inventory.get("cryptographic_assets", [])
    return {
        "endpoint": inventory.get("endpoint"),
        "asset_count": len(assets),
        "hybrid_count": sum(1 for a in assets if a.get("hybrid_kex")),
        "identity_trust": inventory.get("identity", {}).get("trust_verified"),
        "schema": inventory.get("schema")
    }

def prepare_policy_view(policy_result: dict) -> dict:
    """Prepare policy evaluation results for dashboard display."""
    results = policy_result.get("results", [])
    return {
        "policy_name": policy_result.get("policy_name"),
        "coverage": policy_result.get("coverage"),
        "pass_count": sum(1 for r in results if r.get("status") == "pass"),
        "fail_count": sum(1 for r in results if r.get("status") == "fail"),
        "observed_count": sum(1 for r in results if r.get("status") == "observed"),
        "flagged_count": sum(1 for r in results if r.get("status") == "flagged"),
        "unknown_count": sum(1 for r in results if r.get("status") == "unknown"),
        "results": results
    }

def prepare_drift_view(drift_result: dict) -> dict:
    """Prepare drift detection results for dashboard display."""
    return {
        "status": drift_result.get("status"),
        "change_count": len(drift_result.get("changes", [])),
        "changes": drift_result.get("changes", []),
        "fingerprint": drift_result.get("current_fingerprint") or drift_result.get("fingerprint")
    }

def prepare_dashboard(inventory: Optional[dict] = None,
                      policy_result: Optional[dict] = None,
                      drift_result: Optional[dict] = None) -> dict:
    """Combine available observational results into a dashboard payload."""
    payload = {"schema": "qa-dashboard-0.1"}
    if inventory:
        payload["inventory"] = prepare_inventory_view(inventory)
    if policy_result:
        payload["policy"] = prepare_policy_view(policy_result)
    if drift_result:
        payload["drift"] = prepare_drift_view(drift_result)
    payload["scope"] = "Observational summary for dashboard; not enforcement"
    return payload
