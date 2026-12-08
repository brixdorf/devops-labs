#!/bin/bash
set -euo pipefail
docker rm -f dlab-create-bridge >/dev/null 2>&1 || true
docker network rm dlab-create-bridge >/dev/null 2>&1 || true
docker volume rm dlab-create-bridge >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'create-bridge' > /home/user/work/task.txt
