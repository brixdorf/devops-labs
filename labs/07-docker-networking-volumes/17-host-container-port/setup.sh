#!/bin/bash
set -euo pipefail
docker rm -f dlab-host-container-port >/dev/null 2>&1 || true
docker network rm dlab-host-container-port >/dev/null 2>&1 || true
docker volume rm dlab-host-container-port >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'host-container-port' > /home/user/work/task.txt
