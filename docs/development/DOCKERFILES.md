# Dockerfiles

## Production
- `Dockerfile` — Multi-stage production image (runtime + test targets). Use this for releases.
- `packaging/Dockerfile` — Simplified skeleton for signed/reproducible builds.

## Development / Lab only
These are **not** for production deployment:

| File | Purpose |
|------|---------|
| `Dockerfile.pqc` | Isolated OpenSSL 3.5 environment for PQC experiments |
| `Dockerfile.cross` | Cross-implementation validation |
| `Dockerfile.wire` | Wire-level TLS verification |
| `Dockerfile.probe` | Probe engine testing |
| `Dockerfile.probe-netns` | Network-namespace probe testing |
| `Dockerfile.sshtest` | SSH fixture testing |

## Recommendation
- Keep `Dockerfile` as the single production image.
- Clearly label the others as development-only in their headers (already partially done).
- Future work: move development Dockerfiles under `packaging/dev/` if desired.
