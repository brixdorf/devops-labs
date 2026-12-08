#!/bin/bash
set -euo pipefail
rm -f /home/user/listening-port.txt /home/user/listener.pid; python3 -m http.server 18081 --bind 127.0.0.1 >/tmp/lab-listener.log 2>&1 & echo $! > /home/user/listener.pid; sleep 1
