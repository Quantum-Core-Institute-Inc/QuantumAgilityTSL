# RBAC Model Definitions and Enforcement Checklist

## Django-style model sketches

```python
class Organization(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

class Asset(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    parent = models.ForeignKey("self", null=True, blank=True, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    kind = models.CharField(max_length=64)  # host, service, environment, …

class Role(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    name = models.CharField(max_length=64)  # observer, operator, admin
    permissions = models.JSONField(default=list)  # ["asset.view", "scan.run", …]

class Membership(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    role = models.ForeignKey(Role, on_delete=models.PROTECT)
    asset_scope = models.ForeignKey(Asset, null=True, blank=True, on_delete=models.CASCADE)
    # null asset_scope = organization-wide

class AuditEvent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    timestamp = models.DateTimeField(auto_now_add=True)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    action = models.CharField(max_length=128)
    resource_type = models.CharField(max_length=64)
    resource_id = models.CharField(max_length=128, blank=True)
    outcome = models.CharField(max_length=32)  # allow, deny
    detail = models.JSONField(default=dict)
```

## Permission catalog (initial)

| Permission | Description |
|------------|-------------|
| `asset.view` | Read assets and hierarchy |
| `asset.manage` | Create, update, delete assets |
| `scan.run` | Launch authorized scans |
| `authorization.manage` | Create and revoke scan authorizations |
| `report.view` | Read reports and CBOM |
| `report.export` | Export evidence bundles |
| `user.manage` | Manage organization memberships |
| `audit.view` | Read the audit log |

## Enforcement checklist

- [ ] Middleware or decorator extracts current user and organization from the request.
- [ ] Permission check walks asset hierarchy when `asset_scope` is set.
- [ ] Every mutating view and API endpoint calls a central `check_permission` helper.
- [ ] Denied checks still write an `AuditEvent` with `outcome="deny"`.
- [ ] Background jobs re-check the initiating user’s permission before execution.
- [ ] Dashboard templates hide actions the current role cannot perform.
- [ ] Audit log is append-only (no update/delete endpoints).
- [ ] Organization isolation is enforced on every query (filter by `organization_id`).

## Next implementation steps

1. Add the models above to the Django app (or equivalent).
2. Generate and apply migrations.
3. Implement `check_permission(user, org, permission, asset=None)`.
4. Wire the helper into existing dashboard and API views.
5. Add a management command to bootstrap the first organization and admin role.
