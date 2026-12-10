#!/bin/bash
set -euo pipefail
echo APP_ENV=stage > /home/user/deploy.env; rm -f /home/user/preflight.sh
