#!/bin/bash
set -euo pipefail
docker rm -f dlab-remove-container >/dev/null 2>&1 || true
docker network rm dlab-remove-container >/dev/null 2>&1 || true
docker volume rm dlab-remove-container >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'remove-container' > /home/user/work/task.txt
