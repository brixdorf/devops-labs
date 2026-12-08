#!/bin/bash
set -euo pipefail
docker rm -f dlab-loopback-bind >/dev/null 2>&1 || true
docker network rm dlab-loopback-bind >/dev/null 2>&1 || true
docker volume rm dlab-loopback-bind >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'loopback-bind' > /home/user/work/task.txt
