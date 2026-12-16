# Helm chart and signed builds

## Goal
Deployable in regulated environments: signed containers, complete Helm chart, air-gapped path.

## Checklist
- [ ] Complete Helm chart (web, worker, postgres, redis)
- [ ] Document cosign (or equivalent) signing in the release procedure
- [ ] Add air-gapped install notes (image mirror, offline values)
- [ ] Align with existing source digest checks

## Verification
- `helm install` succeeds against kind or a local cluster
- Image signature verifies
