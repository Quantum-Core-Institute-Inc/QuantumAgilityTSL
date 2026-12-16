# Policy Enforcement Points (PEP) Checklist and Sketches

## PEP locations for QuantumAgilityTSL

| Layer | Enforcement mechanism | Fail-closed behavior |
|-------|-----------------------|----------------------|
| Django views | `@require_permission("scan.run")` decorator | Raise `PermissionDenied` |
| DRF / REST API | Permission class on viewsets | Return 403 |
| Background jobs | Explicit re-check of initiating user before execution | Abort job, write audit event |
| Templates | `{% if can_permission "asset.view" %}` (UI only) | Hide controls |
| Querysets | Always filter by `organization_id` | Never return cross-tenant data |

## Core decision helper (PDP sketch)

```python
def check_permission(user, organization, permission, asset=None):
    """Return True if the user may perform the permission in the organization.

    Walks asset hierarchy when asset is provided.
    """
    membership = Membership.objects.filter(
        user=user, organization=organization
    ).select_related("role").first()
    if not membership:
        return False

    allowed = permission in membership.role.permissions
    if not allowed:
        return False

    if asset and membership.asset_scope:
        # Ensure asset is under the scoped subtree
        return is_descendant(asset, membership.asset_scope)
    return True
```

## Decorator sketch (view PEP)

```python
def require_permission(permission):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            org = request.organization  # set by middleware
            asset = kwargs.get("asset")
            if not check_permission(request.user, org, permission, asset):
                AuditEvent.objects.create(
                    organization=org,
                    actor=request.user,
                    action=permission,
                    outcome="deny",
                    resource_type="view",
                    detail={"path": request.path},
                )
                raise PermissionDenied
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator
```

## Enforcement checklist

- [ ] All mutating views use a PEP decorator or equivalent.
- [ ] All API endpoints use a permission class that calls `check_permission`.
- [ ] Background jobs re-validate the original actor before running.
- [ ] Every deny (and optionally every allow) writes an `AuditEvent`.
- [ ] Organization isolation is applied on every queryset.
- [ ] PEPs fail closed when membership or role data is unavailable.
- [ ] Template-level checks exist only as a UX aid, never as the sole control.
- [ ] New endpoints are reviewed for missing PEPs before merge.

## Next steps

1. Implement `check_permission` and the decorator in the codebase.
2. Add organization middleware that attaches `request.organization`.
3. Apply PEPs to existing dashboard and scan views.
4. Add tests that verify deny paths write audit events and return 403.
