#!/bin/bash
set -euo pipefail
docker rm -f dlab-volume-permissions >/dev/null 2>&1 || true
docker network rm dlab-volume-permissions >/dev/null 2>&1 || true
docker volume rm dlab-volume-permissions >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'volume-permissions' > /home/user/work/task.txt
