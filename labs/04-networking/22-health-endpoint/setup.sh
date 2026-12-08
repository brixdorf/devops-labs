#!/bin/bash
set -euo pipefail
rm -rf /tmp/healthroot; mkdir /tmp/healthroot; echo healthy > /tmp/healthroot/health; (cd /tmp/healthroot && python3 -m http.server 18220 --bind 127.0.0.1 >/tmp/net22.log 2>&1 &) ; sleep 1; rm -f /home/user/health.txt
