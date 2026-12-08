#!/bin/bash
set -euo pipefail
docker rm -f dlab-inspect-bridge >/dev/null 2>&1 || true
docker network rm dlab-inspect-bridge >/dev/null 2>&1 || true
docker volume rm dlab-inspect-bridge >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'inspect-bridge' > /home/user/work/task.txt
