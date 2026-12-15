"""Helper to combine drift detection with policy evaluation.

Evidence-first: both drift and policy results are observational.
"""
from typing import Optional
from drift import detect
from policy import evaluate

def observe(previous_inventory: Optional[dict], current_inventory: dict, policy: dict, report: dict) -> dict:
    """Return combined drift and policy observations for an endpoint."""
    drift_result = detect(previous_inventory, current_inventory)
    policy_result = evaluate(report, policy)
    return {
        "schema": "qa-observe-0.1",
        "drift": drift_result,
        "policy": policy_result,
        "scope": "Combined observational summary; not enforcement or certification"
    }
