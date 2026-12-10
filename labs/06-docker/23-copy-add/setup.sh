#!/bin/bash
set -euo pipefail
docker rm -f dlab-copy-add >/dev/null 2>&1 || true
docker network rm dlab-copy-add >/dev/null 2>&1 || true
docker volume rm dlab-copy-add >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'copy-add' > /home/user/work/task.txt
