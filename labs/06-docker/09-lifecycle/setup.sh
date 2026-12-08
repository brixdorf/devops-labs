#!/bin/bash
set -euo pipefail
docker rm -f dlab-lifecycle >/dev/null 2>&1 || true
docker network rm dlab-lifecycle >/dev/null 2>&1 || true
docker volume rm dlab-lifecycle >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'lifecycle' > /home/user/work/task.txt
