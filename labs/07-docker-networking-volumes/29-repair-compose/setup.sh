#!/bin/bash
set -euo pipefail
docker rm -f dlab-repair-compose >/dev/null 2>&1 || true
docker network rm dlab-repair-compose >/dev/null 2>&1 || true
docker volume rm dlab-repair-compose >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'repair-compose' > /home/user/work/task.txt
