#!/bin/bash
set -euo pipefail
docker rm -f dlab-healthcheck >/dev/null 2>&1 || true
docker network rm dlab-healthcheck >/dev/null 2>&1 || true
docker volume rm dlab-healthcheck >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'healthcheck' > /home/user/work/task.txt
