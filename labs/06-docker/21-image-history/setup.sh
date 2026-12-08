#!/bin/bash
set -euo pipefail
docker rm -f dlab-image-history >/dev/null 2>&1 || true
docker network rm dlab-image-history >/dev/null 2>&1 || true
docker volume rm dlab-image-history >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'image-history' > /home/user/work/task.txt
