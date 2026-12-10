#!/bin/bash
set -euo pipefail
docker rm -f dlab-publish-port >/dev/null 2>&1 || true
docker network rm dlab-publish-port >/dev/null 2>&1 || true
docker volume rm dlab-publish-port >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'publish-port' > /home/user/work/task.txt
