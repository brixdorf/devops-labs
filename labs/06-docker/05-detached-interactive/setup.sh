#!/bin/bash
set -euo pipefail
docker rm -f dlab-detached-interactive >/dev/null 2>&1 || true
docker network rm dlab-detached-interactive >/dev/null 2>&1 || true
docker volume rm dlab-detached-interactive >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'detached-interactive' > /home/user/work/task.txt
