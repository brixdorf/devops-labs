#!/bin/bash
set -euo pipefail
docker rm -f dlab-tag-image >/dev/null 2>&1 || true
docker network rm dlab-tag-image >/dev/null 2>&1 || true
docker volume rm dlab-tag-image >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'tag-image' > /home/user/work/task.txt
