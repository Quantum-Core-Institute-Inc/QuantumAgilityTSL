"""Fleet-scale integration of drill results into continuous agility scoring.

Evidence-first. Stores drill records and feeds them into multi-dimensional scoring.
"""
import json
from pathlib import Path
from typing import Any, Dict, List, Optional
from drills import record_drill, summarize
from agility import multi_dimensional

class FleetDrillStore:
    def __init__(self, path: str = "fleet-drills.json"):
        self.path = Path(path)
        self.data: Dict[str, List[dict]] = {}
        if self.path.exists():
            self.data = json.loads(self.path.read_text())

    def save(self):
        self.path.write_text(json.dumps(self.data, indent=2))

    def add_drill(self, endpoint_id: str, name: str, **kwargs) -> dict:
        drill = record_drill(name, **kwargs)
        self.data.setdefault(endpoint_id, []).append(drill)
        self.data[endpoint_id] = self.data[endpoint_id][-100:]
        self.save()
        return drill

    def summary(self, endpoint_id: str) -> dict:
        return summarize(self.data.get(endpoint_id, []))

    def score_with_drills(self, endpoint_id: str, report: dict,
                          config_evidence: Optional[dict] = None,
                          dependency_inventory: Optional[dict] = None) -> dict:
        drills = self.data.get(endpoint_id, [])
        summary = summarize(drills)
        drill_results = None
        if drills:
            drill_results = {
                "hybrid_success": summary.get("hybrid_success_rate", 0) >= 0.8 if summary.get("hybrid_success_rate") is not None else None,
                "rollback_success": summary.get("rollback_success_rate", 0) >= 0.8 if summary.get("rollback_success_rate") is not None else None
            }
        return multi_dimensional(report, config_evidence, dependency_inventory, drill_results)
