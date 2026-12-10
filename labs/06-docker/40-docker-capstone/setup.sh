#!/bin/bash
set -euo pipefail
docker rm -f dlab-docker-capstone >/dev/null 2>&1 || true
docker network rm dlab-docker-capstone >/dev/null 2>&1 || true
docker volume rm dlab-docker-capstone >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'docker-capstone' > /home/user/work/task.txt
