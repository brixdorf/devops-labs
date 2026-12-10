#!/bin/bash
set -euo pipefail
docker rm -f dlab-layer-cache >/dev/null 2>&1 || true
docker network rm dlab-layer-cache >/dev/null 2>&1 || true
docker volume rm dlab-layer-cache >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'layer-cache' > /home/user/work/task.txt
