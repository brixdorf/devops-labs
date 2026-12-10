#!/bin/bash
set -euo pipefail
docker rm -f dlab-persist-data >/dev/null 2>&1 || true
docker network rm dlab-persist-data >/dev/null 2>&1 || true
docker volume rm dlab-persist-data >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'persist-data' > /home/user/work/task.txt
