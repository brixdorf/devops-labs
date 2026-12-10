#!/bin/bash
set -euo pipefail
docker rm -f dlab-network-alias >/dev/null 2>&1 || true
docker network rm dlab-network-alias >/dev/null 2>&1 || true
docker volume rm dlab-network-alias >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'network-alias' > /home/user/work/task.txt
