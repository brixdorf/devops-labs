#!/bin/bash
set -euo pipefail
docker rm -f dlab-save-load >/dev/null 2>&1 || true
docker network rm dlab-save-load >/dev/null 2>&1 || true
docker volume rm dlab-save-load >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'save-load' > /home/user/work/task.txt
