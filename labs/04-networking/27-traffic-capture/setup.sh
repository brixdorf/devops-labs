#!/bin/bash
set -euo pipefail
printf '%s\n' '10.0.0.1 HTTP GET /' '10.0.0.2 HTTP GET /health' '10.0.0.1 SSH' > /home/user/capture.txt; rm -f /home/user/traffic.txt
