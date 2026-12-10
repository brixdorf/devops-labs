#!/bin/bash
set -euo pipefail
docker rm -f dlab-exec-form >/dev/null 2>&1 || true
docker network rm dlab-exec-form >/dev/null 2>&1 || true
docker volume rm dlab-exec-form >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'exec-form' > /home/user/work/task.txt
