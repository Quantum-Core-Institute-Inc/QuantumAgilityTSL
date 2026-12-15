"""Production-oriented multi-tenancy enforcement hooks.

Wraps operations with tenant and RBAC checks. Evidence-first; denies by default when context is missing.
"""
from typing import Any, Callable, Optional
from tenancy_store import TenantStore

def require_permission(store: TenantStore, tenant_id: str, user: str, permission: str):
    """Decorator-style check. Raises PermissionError if denied."""
    def decorator(func: Callable):
        def wrapper(*args, **kwargs):
            if not store.can(tenant_id, user, permission):
                raise PermissionError(f"{user} lacks {permission} in tenant {tenant_id}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

def tenant_context(store: TenantStore, tenant_id: str, user: str) -> dict:
    """Return a context dict for downstream operations."""
    return {
        "tenant_id": tenant_id,
        "user": user,
        "can_read": store.can(tenant_id, user, "read_inventory"),
        "can_scan": store.can(tenant_id, user, "run_scans"),
        "can_admin": store.can(tenant_id, user, "manage_tenants")
    }
