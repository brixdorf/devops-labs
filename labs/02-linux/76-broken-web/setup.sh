#!/bin/bash
set -euo pipefail
rm -f /home/user/web-check.txt /home/user/web.pid; echo PORT=18082 > /home/user/web.env; echo ENDPOINT=http://127.0.0.1:18083 > /home/user/client.env; mkdir -p /tmp/webroot; echo healthy > /tmp/webroot/index.html; (cd /tmp/webroot && python3 -m http.server 18082 --bind 127.0.0.1 >/tmp/web.log 2>&1 & echo $! > /home/user/web.pid); sleep 1
