#!/bin/bash
set -euo pipefail
docker rm -f dlab-basic-dockerfile >/dev/null 2>&1 || true
docker network rm dlab-basic-dockerfile >/dev/null 2>&1 || true
docker volume rm dlab-basic-dockerfile >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'basic-dockerfile' > /home/user/work/task.txt
