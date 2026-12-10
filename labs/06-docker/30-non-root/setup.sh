#!/bin/bash
set -euo pipefail
docker rm -f dlab-non-root >/dev/null 2>&1 || true
docker network rm dlab-non-root >/dev/null 2>&1 || true
docker volume rm dlab-non-root >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'non-root' > /home/user/work/task.txt
