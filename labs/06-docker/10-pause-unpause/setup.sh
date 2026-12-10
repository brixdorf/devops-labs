#!/bin/bash
set -euo pipefail
docker rm -f dlab-pause-unpause >/dev/null 2>&1 || true
docker network rm dlab-pause-unpause >/dev/null 2>&1 || true
docker volume rm dlab-pause-unpause >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'pause-unpause' > /home/user/work/task.txt
