#!/bin/bash
set -euo pipefail
docker rm -f dlab-container-connectivity >/dev/null 2>&1 || true
docker network rm dlab-container-connectivity >/dev/null 2>&1 || true
docker volume rm dlab-container-connectivity >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'container-connectivity' > /home/user/work/task.txt
