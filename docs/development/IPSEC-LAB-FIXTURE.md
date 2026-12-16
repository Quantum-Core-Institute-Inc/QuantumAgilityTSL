# IPsec / IKEv2 Lab Fixture Plan

## Goal
Provide a loopback-only strongSwan (or libreswan) fixture that negotiates a hybrid key exchange so the probe can be tested evidence-first.

## Proposed stack
- strongSwan 6.0+ with RFC 9370 support
- Proposal example: `x25519-ke1_mlkem768`
- Loopback only; no production credentials; short-lived test certificates

## Fixture steps
1. Build a minimal container or local daemon that listens on UDP 500/4500.
2. Configure a hybrid proposal (classical + ML-KEM additional KE).
3. Run the probe against localhost and capture the negotiated transforms.
4. Assert that the evidence record shows `hybrid_kex: observed` when the fixture is running, and `unknown` or `not_observed` when it is not.

## Evidence schema (draft)
```json
{
  "schema": "qa-ipsec-probe-0.1",
  "protocol": "ipsec",
  "classical_ke": "X25519",
  "additional_ke": ["ML-KEM-768"],
  "hybrid_kex": "observed",
  "fragmentation": "observed",
  "status": "verified"
}
```

## Next implementation
- Replace the skeleton in `src/quantumagility/ipsec_probe.py` with real negotiation and parsing.
- Update `protocols.py` coverage status once the fixture passes.
- Keep the probe bounded (deadline, output limit) and authorized-only.
