#!/bin/bash
set -euo pipefail
docker rm -f dlab-image-prune >/dev/null 2>&1 || true
docker network rm dlab-image-prune >/dev/null 2>&1 || true
docker volume rm dlab-image-prune >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'image-prune' > /home/user/work/task.txt
