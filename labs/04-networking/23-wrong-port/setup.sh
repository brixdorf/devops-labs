#!/bin/bash
set -euo pipefail
echo ENDPOINT=http://127.0.0.1:18231 > /home/user/client.env; mkdir -p /tmp/portroot; echo ok >/tmp/portroot/index.html; (cd /tmp/portroot && python3 -m http.server 18230 --bind 127.0.0.1 >/tmp/net23.log 2>&1 &) ; sleep 1; rm -f /home/user/web.txt
