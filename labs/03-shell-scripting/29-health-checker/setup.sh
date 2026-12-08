#!/bin/bash
set -euo pipefail
printf '%s\n' api,200 metrics,200 worker,503 > /home/user/endpoints.csv; printf '%s\n' api,200 metrics,200 > /home/user/all-good.csv; rm -f /home/user/health-check.sh
