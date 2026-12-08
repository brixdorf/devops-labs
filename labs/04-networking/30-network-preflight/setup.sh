#!/bin/bash
set -euo pipefail
rm -f /home/user/network-preflight.sh; python3 -m http.server 18300 --bind 127.0.0.1 >/tmp/net30.log 2>&1 & sleep 1
