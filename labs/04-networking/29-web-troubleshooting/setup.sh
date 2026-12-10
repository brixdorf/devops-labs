#!/bin/bash
set -euo pipefail
printf "%s\n" "api.internal=10.0.0.99" > /home/user/hosts.sim; echo PORT=9999 > /home/user/client.sim; rm -f /home/user/web-report.txt
