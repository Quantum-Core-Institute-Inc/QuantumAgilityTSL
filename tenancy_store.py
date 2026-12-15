"""File-backed multi-tenancy store with basic RBAC enforcement hooks.

Evidence-first organizational persistence. Suitable for single-node deployments.
"""
import json
from pathlib import Path
from typing import Any, Dict, Optional
from tenancy import Tenant, RBAC

class TenantStore:
    def __init__(self, path: str = "tenants.json"):
        self.path = Path(path)
        self.tenants: Dict[str, dict] = {}
        self.rbac = RBAC()
        if self.path.exists():
            self.tenants = json.loads(self.path.read_text())

    def save(self):
        self.path.write_text(json.dumps(self.tenants, indent=2))

    def get_or_create(self, tenant_id: str, name: str) -> dict:
        if tenant_id not in self.tenants:
            self.tenants[tenant_id] = {"name": name, "assets": {}, "roles": {}}
            self.save()
        return self.tenants[tenant_id]

    def assign_role(self, tenant_id: str, user: str, role: str):
        t = self.tenants.setdefault(tenant_id, {"name": tenant_id, "assets": {}, "roles": {}})
        t["roles"].setdefault(user, []).append(role)
        self.save()

    def can(self, tenant_id: str, user: str, permission: str) -> bool:
        tdata = self.tenants.get(tenant_id, {})
        tenant = Tenant(tenant_id, tdata.get("name", tenant_id))
        tenant.roles = tdata.get("roles", {})
        return self.rbac.can(tenant, user, permission)
