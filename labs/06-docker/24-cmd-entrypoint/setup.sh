#!/bin/bash
set -euo pipefail
docker rm -f dlab-cmd-entrypoint >/dev/null 2>&1 || true
docker network rm dlab-cmd-entrypoint >/dev/null 2>&1 || true
docker volume rm dlab-cmd-entrypoint >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'cmd-entrypoint' > /home/user/work/task.txt
