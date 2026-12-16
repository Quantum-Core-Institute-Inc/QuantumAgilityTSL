#!/bin/sh
set -e
swanctl --load-all
swanctl --initiate --child lab-child || true
exec tail -f /var/log/charon.log
