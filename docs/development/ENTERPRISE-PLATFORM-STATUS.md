# Enterprise Platform Status

## Multi-tenancy and stronger RBAC
- Current authorization model is single-tenant and staff-oriented.
- Asset hierarchies and role-based access controls are not yet implemented.

## Public API + webhooks for SIEM/GRC
- No stable public REST API or webhook delivery exists.

## Helm chart and signed/reproducible container builds
- Self-hosted Compose exists; Helm chart and signed/reproducible image pipeline are missing.

## Next steps
1. Design tenant and RBAC model (org → asset hierarchy → roles).
2. Define a versioned public API surface and webhook event schema.
3. Add a minimal Helm chart and document image signing approach (cosign or equivalent).

These items are required for multi-organization enterprise use.
