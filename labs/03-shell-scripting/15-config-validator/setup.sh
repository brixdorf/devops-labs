#!/bin/bash
set -euo pipefail
printf '%s\n' APP_ENV=prod PORT=8080 LOG_LEVEL=info > /home/user/good.env; printf '%s\n' APP_ENV=prod PORT=8080 > /home/user/bad.env; rm -f /home/user/validate-env.sh
