#!/bin/bash
set -euo pipefail
docker rm -f dlab-secret-layers >/dev/null 2>&1 || true
docker network rm dlab-secret-layers >/dev/null 2>&1 || true
docker volume rm dlab-secret-layers >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'secret-layers' > /home/user/work/task.txt
