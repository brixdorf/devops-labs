#!/bin/bash
set -euo pipefail
docker rm -f dlab-workdir-user >/dev/null 2>&1 || true
docker network rm dlab-workdir-user >/dev/null 2>&1 || true
docker volume rm dlab-workdir-user >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'workdir-user' > /home/user/work/task.txt
