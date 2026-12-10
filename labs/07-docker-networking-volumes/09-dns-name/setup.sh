#!/bin/bash
set -euo pipefail
docker rm -f dlab-dns-name >/dev/null 2>&1 || true
docker network rm dlab-dns-name >/dev/null 2>&1 || true
docker volume rm dlab-dns-name >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'dns-name' > /home/user/work/task.txt
