# Deployment Guide — QuantumAgilityTSL

Quantum Core Institute fork. Self-hosted by default.

## Local Development

```bash
git clone https://github.com/Quantum-Core-Institute-Inc/QuantumAgilityTSL.git
cd QuantumAgilityTSL
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scanner.py tls --target localhost
```

## Container

```bash
docker build -f packaging/Dockerfile -t quantumagilitytsl:0.1.0 .
docker run --rm -p 8000:8000 quantumagilitytsl:0.1.0
```

For signed builds, use cosign after building:
```bash
cosign sign --key cosign.key quantumagilitytsl:0.1.0
```

## Helm (Kubernetes)

```bash
helm install qats packaging/helm/ --set image.tag=0.1.0
```

See `packaging/helm/values.yaml` for scanner concurrency and persistence options.

## Air-gapped

Use `packaging/airgap.sh` to prepare a bundle, then transfer and install offline.

## Production Notes

- Enforce network policy for any remote scanning.
- Use the database backends in `db_backends.py` for tenancy and fleet persistence.
- Enable RBAC via `tenancy_enforcement.py`.
- No mandatory outbound connections.

## First Release

Tag `v0.1.0-qci` marks the initial Quantum Core Institute branded foundations release.
