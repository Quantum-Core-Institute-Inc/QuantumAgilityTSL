# IPsec / IKEv2 Lab Fixture

## Goal
Loopback-only strongSwan fixture that negotiates a hybrid key exchange (X25519 + ML-KEM-768) so the probe can be tested evidence-first.

## Files
- `lab/ipsec/Dockerfile`
- `lab/ipsec/swanctl.conf` — proposal `x25519-ke1_mlkem768`
- `lab/ipsec/start.sh`
- `src/quantumagility/ipsec_probe.py` — `ipsec_scan(..., lab_fixture=True)`

## Usage
```bash
cd lab/ipsec
docker build -t qa-ipsec-lab .
docker run --rm --network host qa-ipsec-lab
```

Then, from the host (with swanctl available):
```python
from quantumagility.ipsec_probe import ipsec_scan
print(ipsec_scan("127.0.0.1", authorized=True, lab_fixture=True))
```

## Evidence schema
```json
{
  "schema": "qa-ipsec-probe-0.1",
  "protocol": "ipsec",
  "classical_ke": "X25519",
  "additional_ke": ["ML-KEM-768"],
  "hybrid_kex": "observed",
  "status": "verified"
}
```

## Notes
- Lab only. Do not expose UDP 500/4500.
- PSK is a short test secret.
- Full active negotiation (without swanctl) is still pending.
- Update `protocols.py` coverage status once the fixture is confirmed working.
