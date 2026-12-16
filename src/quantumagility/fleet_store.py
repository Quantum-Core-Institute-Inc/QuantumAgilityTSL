"""Fleet-scale storage and alerting foundation for cryptographic inventories and drift.

Evidence-first, in-memory or simple file-backed store. No mandatory external services.

Moved from repository root into the installable package.
"""
import json
from pathlib import Path
from typing import Any, Dict, List, Optional
from datetime import datetime, timezone

class FleetStore:
    """Simple file-backed store for endpoint inventories and drift events."""
    def __init__(self, path: str = "fleet-store.json"):
        self.path = Path(path)
        self.data: Dict[str, Any] = {"endpoints": {}, "alerts": []}
        if self.path.exists():
            self.data = json.loads(self.path.read_text())

    def save(self):
        self.path.write_text(json.dumps(self.data, indent=2))

    def record_inventory(self, endpoint_id: str, inventory: dict):
        self.data["endpoints"].setdefault(endpoint_id, {"history": []})
        self.data["endpoints"][endpoint_id]["history"].append({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "inventory": inventory
        })
        self.data["endpoints"][endpoint_id]["history"] = self.data["endpoints"][endpoint_id]["history"][-50:]
        self.save()

    def latest(self, endpoint_id: str) -> Optional[dict]:
        hist = self.data["endpoints"].get(endpoint_id, {}).get("history", [])
        return hist[-1]["inventory"] if hist else None

    def alert_on_drift(self, endpoint_id: str, drift_result: dict):
        if drift_result.get("status") == "drift" and drift_result.get("changes"):
            alert = {
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "endpoint": endpoint_id,
                "change_count": len(drift_result["changes"]),
                "changes": drift_result["changes"]
            }
            self.data["alerts"].append(alert)
            self.data["alerts"] = self.data["alerts"][-200:]
            self.save()
            return alert
        return None

    def recent_alerts(self, limit: int = 20) -> List[dict]:
        return self.data["alerts"][-limit:]
