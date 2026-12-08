#!/bin/bash
set -euo pipefail
docker rm -f dlab-inspect-state >/dev/null 2>&1 || true
docker network rm dlab-inspect-state >/dev/null 2>&1 || true
docker volume rm dlab-inspect-state >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'inspect-state' > /home/user/work/task.txt
