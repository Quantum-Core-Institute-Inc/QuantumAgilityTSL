"""Multi-tenancy, RBAC, and asset hierarchy scaffold.

Evidence-first organizational model. Does not enforce access by itself.

Moved from repository root into the installable package.
"""
from typing import Any, Dict, List, Optional

class Tenant:
    def __init__(self, tenant_id: str, name: str):
        self.tenant_id = tenant_id
        self.name = name
        self.assets: Dict[str, dict] = {}
        self.roles: Dict[str, List[str]] = {}  # user -> roles

    def add_asset(self, asset_id: str, parent: Optional[str] = None, metadata: Optional[dict] = None):
        self.assets[asset_id] = {"parent": parent, "metadata": metadata or {}}

    def assign_role(self, user: str, role: str):
        self.roles.setdefault(user, []).append(role)

class RBAC:
    """Simple role-based access scaffold."""
    PERMISSIONS = {
        "viewer": ["read_inventory", "read_reports"],
        "operator": ["read_inventory", "read_reports", "run_scans"],
        "admin": ["read_inventory", "read_reports", "run_scans", "manage_tenants"]
    }

    def can(self, tenant: Tenant, user: str, permission: str) -> bool:
        roles = tenant.roles.get(user, [])
        for role in roles:
            if permission in self.PERMISSIONS.get(role, []):
                return True
        return False
