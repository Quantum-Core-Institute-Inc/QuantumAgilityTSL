"""Production database backend interfaces for tenancy and fleet stores.

Abstracts persistence so file-backed stores can be replaced with PostgreSQL, SQLite, etc.
Evidence-first; implementations must preserve observational semantics.
"""
from typing import Any, Dict, List, Optional, Protocol

class TenantBackend(Protocol):
    def get_tenant(self, tenant_id: str) -> Optional[dict]: ...
    def save_tenant(self, tenant_id: str, data: dict) -> None: ...
    def list_tenants(self) -> List[str]: ...

class FleetBackend(Protocol):
    def record_inventory(self, endpoint_id: str, inventory: dict) -> None: ...
    def latest_inventory(self, endpoint_id: str) -> Optional[dict]: ...
    def recent_alerts(self, limit: int = 20) -> List[dict]: ...

class SQLiteTenantBackend:
    """Example SQLite-backed tenant store."""
    def __init__(self, path: str = "tenants.db"):
        import sqlite3
        self.conn = sqlite3.connect(path)
        self.conn.execute("CREATE TABLE IF NOT EXISTS tenants (id TEXT PRIMARY KEY, data TEXT)")
        self.conn.commit()

    def get_tenant(self, tenant_id: str) -> Optional[dict]:
        import json
        row = self.conn.execute("SELECT data FROM tenants WHERE id=?", (tenant_id,)).fetchone()
        return json.loads(row[0]) if row else None

    def save_tenant(self, tenant_id: str, data: dict) -> None:
        import json
        self.conn.execute("INSERT OR REPLACE INTO tenants (id, data) VALUES (?, ?)",
                          (tenant_id, json.dumps(data)))
        self.conn.commit()

    def list_tenants(self) -> List[str]:
        return [r[0] for r in self.conn.execute("SELECT id FROM tenants")]

class SQLiteFleetBackend:
    """Example SQLite-backed fleet store."""
    def __init__(self, path: str = "fleet.db"):
        import sqlite3
        self.conn = sqlite3.connect(path)
        self.conn.execute("""CREATE TABLE IF NOT EXISTS inventories
                             (endpoint TEXT, timestamp TEXT, data TEXT)""")
        self.conn.execute("""CREATE TABLE IF NOT EXISTS alerts
                             (timestamp TEXT, endpoint TEXT, data TEXT)""")
        self.conn.commit()

    def record_inventory(self, endpoint_id: str, inventory: dict) -> None:
        import json
        from datetime import datetime, timezone
        self.conn.execute("INSERT INTO inventories VALUES (?, ?, ?)",
                          (endpoint_id, datetime.now(timezone.utc).isoformat(), json.dumps(inventory)))
        self.conn.commit()

    def latest_inventory(self, endpoint_id: str) -> Optional[dict]:
        import json
        row = self.conn.execute(
            "SELECT data FROM inventories WHERE endpoint=? ORDER BY timestamp DESC LIMIT 1",
            (endpoint_id,)).fetchone()
        return json.loads(row[0]) if row else None

    def recent_alerts(self, limit: int = 20) -> List[dict]:
        import json
        rows = self.conn.execute(
            "SELECT data FROM alerts ORDER BY timestamp DESC LIMIT ?", (limit,)).fetchall()
        return [json.loads(r[0]) for r in rows]
