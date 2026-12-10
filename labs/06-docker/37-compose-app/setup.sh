#!/bin/bash
set -euo pipefail
docker rm -f dlab-compose-app >/dev/null 2>&1 || true
docker network rm dlab-compose-app >/dev/null 2>&1 || true
docker volume rm dlab-compose-app >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'compose-app' > /home/user/work/task.txt
