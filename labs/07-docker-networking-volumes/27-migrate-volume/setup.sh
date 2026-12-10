#!/bin/bash
set -euo pipefail
docker rm -f dlab-migrate-volume >/dev/null 2>&1 || true
docker network rm dlab-migrate-volume >/dev/null 2>&1 || true
docker volume rm dlab-migrate-volume >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'migrate-volume' > /home/user/work/task.txt
