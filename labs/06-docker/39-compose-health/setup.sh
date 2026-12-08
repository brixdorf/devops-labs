#!/bin/bash
set -euo pipefail
docker rm -f dlab-compose-health >/dev/null 2>&1 || true
docker network rm dlab-compose-health >/dev/null 2>&1 || true
docker volume rm dlab-compose-health >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'compose-health' > /home/user/work/task.txt
