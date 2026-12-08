#!/bin/bash
set -euo pipefail
docker rm -f dlab-repair-isolation >/dev/null 2>&1 || true
docker network rm dlab-repair-isolation >/dev/null 2>&1 || true
docker volume rm dlab-repair-isolation >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'repair-isolation' > /home/user/work/task.txt
