#!/bin/bash
set -euo pipefail
docker rm -f dlab-multiple-networks >/dev/null 2>&1 || true
docker network rm dlab-multiple-networks >/dev/null 2>&1 || true
docker volume rm dlab-multiple-networks >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'multiple-networks' > /home/user/work/task.txt
