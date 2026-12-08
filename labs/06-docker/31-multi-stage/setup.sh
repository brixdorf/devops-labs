#!/bin/bash
set -euo pipefail
docker rm -f dlab-multi-stage >/dev/null 2>&1 || true
docker network rm dlab-multi-stage >/dev/null 2>&1 || true
docker volume rm dlab-multi-stage >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'multi-stage' > /home/user/work/task.txt
