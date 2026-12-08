#!/bin/bash
set -euo pipefail
docker rm -f dlab-pull-inspect >/dev/null 2>&1 || true
docker network rm dlab-pull-inspect >/dev/null 2>&1 || true
docker volume rm dlab-pull-inspect >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'pull-inspect' > /home/user/work/task.txt
