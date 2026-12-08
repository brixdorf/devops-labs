#!/bin/bash
set -euo pipefail
docker rm -f dlab-reduce-size >/dev/null 2>&1 || true
docker network rm dlab-reduce-size >/dev/null 2>&1 || true
docker volume rm dlab-reduce-size >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'reduce-size' > /home/user/work/task.txt
