#!/bin/bash
set -euo pipefail
docker rm -f dlab-signals >/dev/null 2>&1 || true
docker network rm dlab-signals >/dev/null 2>&1 || true
docker volume rm dlab-signals >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'signals' > /home/user/work/task.txt
