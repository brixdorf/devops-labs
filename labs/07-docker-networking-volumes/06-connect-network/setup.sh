#!/bin/bash
set -euo pipefail
docker rm -f dlab-connect-network >/dev/null 2>&1 || true
docker network rm dlab-connect-network >/dev/null 2>&1 || true
docker volume rm dlab-connect-network >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'connect-network' > /home/user/work/task.txt
