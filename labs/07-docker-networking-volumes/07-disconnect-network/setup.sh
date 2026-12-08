#!/bin/bash
set -euo pipefail
docker rm -f dlab-disconnect-network >/dev/null 2>&1 || true
docker network rm dlab-disconnect-network >/dev/null 2>&1 || true
docker volume rm dlab-disconnect-network >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'disconnect-network' > /home/user/work/task.txt
