#!/bin/bash
set -euo pipefail
printf '%s\n' 'LISTEN 0 128 0.0.0.0:8080 users:((python3,pid=4242,fd=3))' > /home/user/sockets.txt; rm -f /home/user/port-process.txt
