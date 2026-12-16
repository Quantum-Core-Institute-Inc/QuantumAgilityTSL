# IPsec / IKEv2 Lab Fixture

## Goal
Loopback-only strongSwan fixture that negotiates a hybrid key exchange (X25519 + ML-KEM-768) so the probe can be tested evidence-first.

## Files
- `lab/ipsec/Dockerfile`
- `lab/ipsec/swanctl.conf` — proposal `x25519-ke1_mlkem768`
- `lab/ipsec/start.sh`
- `lab/ipsec/verify.sh` — end-to-end verification script
- `src/quantumagility/ipsec_probe.py` — `ipsec_scan(..., lab_fixture=True)`

## Quick verification
From the repository root on a Linux host with Docker, Python, and swanctl:
```bash
chmod +x lab/ipsec/verify.sh
./lab/ipsec/verify.sh
```

Expected final line: `PASS: hybrid key exchange observed`

## Manual usage
From the repository root on a Linux host with Docker, Python, and swanctl:
```bash
repo="$PWD"
socket_dir="$(mktemp -d)"
chmod 700 "$socket_dir"
docker build -t qa-ipsec-lab "$repo/lab/ipsec"
docker run -d --rm --name qa-ipsec-lab --network none \
  --cap-add NET_ADMIN --cap-add NET_RAW \
  -v "$socket_dir:/run/strongswan" qa-ipsec-lab
docker logs -f qa-ipsec-lab  # wait for "initiate completed successfully", then Ctrl-C
printf 'swanctl { socket = unix://%s/charon.vici }\n' "$socket_dir" > "$socket_dir/client.conf"
```

Run the probe with permission to access the private directory and socket:
```bash
cd /tmp
sudo env STRONGSWAN_CONF="$socket_dir/client.conf" PYTHONPATH="$repo/src" python3 - <<'PY'
from quantumagility.ipsec_probe import ipsec_scan
print(ipsec_scan("127.0.0.1", authorized=True, lab_fixture=True))
PY
docker stop qa-ipsec-lab
rm -rf "$socket_dir"
```

The VICI socket grants control of the fixture daemon; keep the directory private.
The isolated container performs a childless IKE negotiation on its own loopback
interface. The fixture probe accepts only `127.0.0.1:500`.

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
- Run `lab/ipsec/verify.sh` to confirm the fixture end-to-end before updating protocol coverage status.
