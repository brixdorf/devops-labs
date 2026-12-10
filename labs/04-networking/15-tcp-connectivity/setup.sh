#!/bin/bash
set -euo pipefail
rm -f /home/user/tcp.txt; python3 -m http.server 18150 --bind 127.0.0.1 >/tmp/net15.log 2>&1 & echo $! > /tmp/net15.pid; sleep 1
