#!/bin/sh
set -e
mkdir -p /run/strongswan
/usr/lib/ipsec/charon &
charon_pid=$!
trap 'kill "$charon_pid" 2>/dev/null || true; wait "$charon_pid" 2>/dev/null || true' EXIT
trap 'exit 0' TERM INT

ready=0
for attempt in $(seq 1 30); do
    if swanctl --stats >/dev/null 2>&1; then
        ready=1
        break
    fi
    if ! kill -0 "$charon_pid" 2>/dev/null; then
        echo "charon exited before VICI became ready" >&2
        exit 1
    fi
    sleep 1
done
if [ "$ready" -ne 1 ]; then
    echo "timed out waiting for VICI" >&2
    exit 1
fi

swanctl --load-all
swanctl --initiate --ike lab-hybrid
wait "$charon_pid"
