# Protocol Coverage & External Adapters Status

## Protocol coverage
- TLS 1.3 and SSH hybrid key exchange are implemented.
- Planned but not yet implemented: QUIC, IPsec/IKEv2, DTLS, additional hybrid groups, ML-DSA variants.

## External scanner adapters
- Adapter directory exists but concrete integrations with external CBOM/software scanners are still stubs.

## Next steps
1. Add probe stubs for QUIC and IPsec that follow the evidence-first model.
2. Define a clear adapter interface for external CBOM scanners.
3. Implement at least one concrete adapter (e.g., for a known software CBOM tool).
4. Document observed-vs-inferred distinctions for each new protocol.

This work expands observation surface while preserving the evidence-first principle.
