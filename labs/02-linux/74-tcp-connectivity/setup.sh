#!/bin/bash
set -euo pipefail
rm -f /home/user/tcp-status.txt /home/user/tcp-server.pid; python3 -m http.server 18080 --bind 127.0.0.1 >/tmp/lab-http.log 2>&1 & echo $! > /home/user/tcp-server.pid; sleep 1
