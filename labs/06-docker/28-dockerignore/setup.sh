#!/bin/bash
set -euo pipefail
docker rm -f dlab-dockerignore >/dev/null 2>&1 || true
docker network rm dlab-dockerignore >/dev/null 2>&1 || true
docker volume rm dlab-dockerignore >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'dockerignore' > /home/user/work/task.txt
