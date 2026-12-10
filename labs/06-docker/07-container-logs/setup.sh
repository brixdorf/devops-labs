#!/bin/bash
set -euo pipefail
docker rm -f dlab-container-logs >/dev/null 2>&1 || true
docker network rm dlab-container-logs >/dev/null 2>&1 || true
docker volume rm dlab-container-logs >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'container-logs' > /home/user/work/task.txt
