#!/bin/sh
# End-to-end verification for the IPsec hybrid lab fixture.
# Requires: Docker, Python 3, swanctl on the host, and permission to access the socket.
set -eu

repo="$(cd "$(dirname "$0")/../.." && pwd)"
socket_dir="$(mktemp -d)"
chmod 700 "$socket_dir"

cleanup() {
  docker stop qa-ipsec-lab >/dev/null 2>&1 || true
  rm -rf "$socket_dir"
}
trap cleanup EXIT

echo "Building fixture..."
docker build -t qa-ipsec-lab "$repo/lab/ipsec"

echo "Starting fixture..."
docker run -d --rm --name qa-ipsec-lab --network none \
  --cap-add NET_ADMIN --cap-add NET_RAW \
  -v "$socket_dir:/run/strongswan" qa-ipsec-lab

echo "Waiting for negotiation..."
for i in 1 2 3 4 5 6 7 8 9 10; do
  if docker logs qa-ipsec-lab 2>&1 | grep -q "initiate completed successfully"; then
    break
  fi
  sleep 2
done

printf 'swanctl { socket = unix://%s/charon.vici }\n' "$socket_dir" > "$socket_dir/client.conf"

echo "Running probe..."
cd /tmp
STRONGSWAN_CONF="$socket_dir/client.conf" PYTHONPATH="$repo/src" python3 - <<'PY'
from quantumagility.ipsec_probe import ipsec_scan
import json
result = ipsec_scan("127.0.0.1", authorized=True, lab_fixture=True)
print(json.dumps(result, indent=2))
assert result["status"] == "verified", f"expected verified, got {result['status']}"
assert result["hybrid_kex"] == "observed"
assert "ML-KEM-768" in result["additional_ke"]
print("PASS: hybrid key exchange observed")
PY

echo "Verification complete."
