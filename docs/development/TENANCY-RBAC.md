# Multi-tenancy and RBAC

## Model
- Organization (tenant)
- Asset hierarchy under organization
- Roles: observer, operator, admin
- Audit log of authorization and scan actions

## Next steps
1. Define Django models or equivalent for Organization, Role, AuditEvent.
2. Enforce RBAC on dashboard and API endpoints.
3. Document audit log retention.
