#!/bin/bash
set -euo pipefail
docker rm -f dlab-export-vs-save >/dev/null 2>&1 || true
docker network rm dlab-export-vs-save >/dev/null 2>&1 || true
docker volume rm dlab-export-vs-save >/dev/null 2>&1 || true
rm -rf /home/user/work && mkdir -p /home/user/work
printf '%s\n' 'export-vs-save' > /home/user/work/task.txt
