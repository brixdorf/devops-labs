#!/bin/bash
set -euo pipefail
printf '%s\n' '10.0.0.1 dev eth0 REACHABLE' '10.0.0.2 dev eth0 FAILED' '10.0.0.3 dev eth0 REACHABLE' > /home/user/neighbors.txt; rm -f /home/user/reachable.txt
