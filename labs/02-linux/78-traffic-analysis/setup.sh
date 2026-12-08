#!/bin/bash
set -euo pipefail
printf '%s\n' '10.0.0.5 -> 10.0.0.10 TCP 51500 > 80 HTTP GET /' '10.0.0.6 -> 10.0.0.10 TCP 51501 > 80 HTTP GET /health' '10.0.0.5 -> 10.0.0.10 TCP 51502 > 22 SSH' > /home/user/capture.log; rm -f /home/user/http-count.txt /home/user/source-ips.txt
