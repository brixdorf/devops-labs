#!/bin/bash
set -euo pipefail
docker rm -f dlab-network-volume-capstone >/dev/null 2>&1 || true
docker network rm dlab-network-volume-capstone >/dev/null 2>&1 || true
docker volume rm dlab-network-volume-capstone >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'network-volume-capstone' > /home/user/work/task.txt
