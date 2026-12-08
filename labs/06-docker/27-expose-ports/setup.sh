#!/bin/bash
set -euo pipefail
docker rm -f dlab-expose-ports >/dev/null 2>&1 || true
docker network rm dlab-expose-ports >/dev/null 2>&1 || true
docker volume rm dlab-expose-ports >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'expose-ports' > /home/user/work/task.txt
