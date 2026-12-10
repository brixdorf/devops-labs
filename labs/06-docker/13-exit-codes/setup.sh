#!/bin/bash
set -euo pipefail
docker rm -f dlab-exit-codes >/dev/null 2>&1 || true
docker network rm dlab-exit-codes >/dev/null 2>&1 || true
docker volume rm dlab-exit-codes >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'exit-codes' > /home/user/work/task.txt
