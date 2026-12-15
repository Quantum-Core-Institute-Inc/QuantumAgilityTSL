# Packaging Notes

Foundations for enterprise packaging.

## Helm
- Chart skeleton can be added under `packaging/helm/`.
- Values should expose scanner image, network policy, and persistence for fleet store.

## Air-gapped
- All dependencies should be vendored or mirrored.
- No mandatory outbound telemetry.
- Offline OpenSSL and scanner binaries supported.

## Reproducible builds
- Pin Python dependencies in `requirements.txt`.
- Record scanner and assessment versions in every report.
- Container builds should use digest-pinned base images.

These notes guide later packaging work while remaining self-hosted by default.
