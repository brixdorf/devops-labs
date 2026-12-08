#!/bin/bash
set -euo pipefail
mkdir -p /home/user/demo; echo 'Active: failed' > /home/user/service-status.txt; echo 'demo: Permission denied: /home/user/demo/app.conf' > /home/user/journal.log; echo PORT=8080 > /home/user/demo/app.conf; chmod 600 /home/user/demo/app.conf; rm -f /home/user/diagnosis.txt
