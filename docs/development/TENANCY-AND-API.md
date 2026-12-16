# Multi-tenancy and operational API

## Multi-tenancy
- Real asset hierarchies (Organization → Asset → Endpoint)
- Role-based access with inheritance
- Audit logging for permission decisions and data access
- Fail-closed enforcement at UI, API, and job layers

## REST API + webhooks
- Stable versioned REST API for inventories, reports, and alerts
- Webhooks for SIEM/GRC integration (drift, readiness change, authorization events)
- Authentication via API keys or service accounts scoped to a tenant
- Rate limiting and audit on all external calls

## Verification
- Asset hierarchy queries respect tenant boundaries
- Webhook delivery is signed and retryable
- Audit events are written for access and delivery
