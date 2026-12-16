# Protocol coverage and external adapters

## Protocols
- QUIC: observe hybrid groups inherited from TLS 1.3.
- DTLS: observe hybrid groups analogous to TLS.
- IPsec: promote the lab fixture probe toward a production-capable authorized probe.
- Additional hybrid groups as OpenSSL support expands.

## External adapters
- Replace stub adapters with concrete CBOM/software scanner integrations.
- Keep evidence-first: missing data remains unknown, not failed.
- Document expected input formats and mapping to the internal inventory schema.

## Verification
- Lab fixtures for QUIC and DTLS produce evidence records.
- At least one concrete software CBOM adapter passes a fixture test.
