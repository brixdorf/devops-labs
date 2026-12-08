#!/bin/bash
set -euo pipefail
rm -f /home/user/headers.txt; python3 -m http.server 18200 --bind 127.0.0.1 >/tmp/net20.log 2>&1 & sleep 1
