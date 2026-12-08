#!/bin/bash
set -euo pipefail
rm -f /home/user/listener.txt; python3 -m http.server 18160 --bind 127.0.0.1 >/tmp/net16.log 2>&1 & echo $! >/tmp/net16.pid; sleep 1
