#!/bin/bash
set -euo pipefail
docker rm -f dlab-tags-digests >/dev/null 2>&1 || true
docker network rm dlab-tags-digests >/dev/null 2>&1 || true
docker volume rm dlab-tags-digests >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'tags-digests' > /home/user/work/task.txt
