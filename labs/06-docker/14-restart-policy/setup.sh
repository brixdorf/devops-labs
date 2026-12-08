#!/bin/bash
set -euo pipefail
docker rm -f dlab-restart-policy >/dev/null 2>&1 || true
docker network rm dlab-restart-policy >/dev/null 2>&1 || true
docker volume rm dlab-restart-policy >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'restart-policy' > /home/user/work/task.txt
