#!/bin/bash
set -euo pipefail
docker rm -f dlab-restore-volume >/dev/null 2>&1 || true
docker network rm dlab-restore-volume >/dev/null 2>&1 || true
docker volume rm dlab-restore-volume >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'restore-volume' > /home/user/work/task.txt
