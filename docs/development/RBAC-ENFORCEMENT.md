# RBAC enforcement

## Goal
Multi-tenancy + RBAC with audit logging and PEP enforcement.

## Checklist
- [ ] Implement permission check helper (see PEP-CHECKLIST.md)
- [ ] Enforce on at least one view and one API endpoint (fail-closed)
- [ ] Write AuditEvent on allow and deny
- [ ] Scope queries to the caller's organization
- [ ] Document role catalog and inheritance

## Verification
- Unauthorized call returns 403 and writes an audit event
- Authorized call succeeds and is scoped to the tenant
