"""Automated evidence collection hooks for playbooks.

Attaches scanner reports, inventories, and drill results to playbook steps.
Does not perform changes.
"""
from typing import Any, Dict, Optional
from playbook_helper import record_step

def attach_scanner_report(run: dict, step_name: str, report: dict) -> dict:
    """Attach a scanner report as evidence to a playbook step."""
    evidence = {
        "scanner_version": report.get("version"),
        "mode": report.get("mode"),
        "target": report.get("target"),
        "timestamp": report.get("timestamp")
    }
    return record_step(run, step_name, evidence=evidence, success=True)

def attach_inventory(run: dict, step_name: str, inventory: dict) -> dict:
    """Attach a CBOM inventory summary as evidence."""
    evidence = {
        "schema": inventory.get("schema"),
        "asset_count": len(inventory.get("cryptographic_assets", [])),
        "source_sha256": inventory.get("source_sha256")
    }
    return record_step(run, step_name, evidence=evidence, success=True)

def attach_drill(run: dict, step_name: str, drill: dict) -> dict:
    """Attach a drill result as evidence."""
    evidence = {
        "name": drill.get("name"),
        "hybrid_success": drill.get("hybrid_success"),
        "rollback_success": drill.get("rollback_success"),
        "duration_seconds": drill.get("duration_seconds")
    }
    return record_step(run, step_name, evidence=evidence, success=drill.get("hybrid_success"))
