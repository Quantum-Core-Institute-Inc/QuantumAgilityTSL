# Helm chart, signed builds, and migration playbooks

## Packaging
- Complete Helm chart for self-hosted deployment
- Signed container images (cosign or equivalent)
- Reproducible builds aligned with existing source digest checks
- Air-gapped install path documented

## Migration playbooks
- Guided playbooks for hybrid key exchange rollout
- Measured agility drills at scale (baseline → hybrid → rollback)
- Evidence collection for each drill step
- Operator runbooks for common failure modes

## Verification
- Helm install succeeds against a local cluster or kind
- Image signature verifies
- A sample playbook produces an evidence bundle
