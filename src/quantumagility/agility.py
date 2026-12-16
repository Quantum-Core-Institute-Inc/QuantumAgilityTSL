"""Multi-dimensional crypto-agility scoring.

Moves beyond simple endpoint readiness by incorporating configuration evidence,
dependency inventory, and measured change/rollback capability.
Evidence-first: missing evidence remains unknown, not failed.

Moved from repository root into the installable package.
"""
from typing import Any, Dict, List, Optional

SCHEMA = "qa-agility-0.1"

def score_dimension(name: str, value: Optional[float], weight: float, evidence: Any) -> dict:
    return {"name": name, "value": value, "weight": weight, "evidence": evidence}

def multi_dimensional(report: dict, config_evidence: Optional[dict] = None,
                      dependency_inventory: Optional[dict] = None,
                      drill_results: Optional[dict] = None) -> dict:
    """Produce a multi-dimensional agility assessment.

    Dimensions:
    - endpoint_observation (from scanner report)
    - configuration_control (requires supplied config evidence)
    - dependency_replaceability (requires supplied dependency inventory)
    - measured_change (requires supplied drill / rollback results)
    """
    r = report.get("result", {})
    mode = report.get("mode")
    dimensions = []

    # Endpoint observation dimension
    hybrid = bool(r.get("verified_hybrid_groups"))
    dimensions.append(score_dimension(
        "endpoint_observation", 1.0 if hybrid else 0.0 if r.get("baseline", {}).get("established") else None,
        30, {"hybrid_observed": hybrid, "mode": mode}
    ))

    # Configuration control
    config_val = None
    if config_evidence:
        config_val = 1.0 if config_evidence.get("hybrid_default_possible") else 0.5
    dimensions.append(score_dimension(
        "configuration_control", config_val, 25, config_evidence
    ))

    # Dependency replaceability
    dep_val = None
    if dependency_inventory:
        pq_libs = dependency_inventory.get("pq_capable_libraries", [])
        dep_val = 1.0 if pq_libs else 0.0
    dimensions.append(score_dimension(
        "dependency_replaceability", dep_val, 20, dependency_inventory
    ))

    # Measured change / rollback
    drill_val = None
    if drill_results:
        success = drill_results.get("hybrid_success") and drill_results.get("rollback_success")
        drill_val = 1.0 if success else 0.5 if drill_results.get("hybrid_success") else 0.0
    dimensions.append(score_dimension(
        "measured_change", drill_val, 25, drill_results
    ))

    measured = [d for d in dimensions if d["value"] is not None]
    total_weight = sum(d["weight"] for d in dimensions)
    earned = sum(d["weight"] * d["value"] for d in measured)
    measured_weight = sum(d["weight"] for d in measured)

    return {
        "schema": SCHEMA,
        "dimensions": dimensions,
        "score_on_measured": round(100 * earned / measured_weight, 1) if measured_weight else None,
        "coverage_percent": round(100 * measured_weight / total_weight, 1),
        "scope": "Multi-dimensional agility; missing evidence remains unknown"
    }
