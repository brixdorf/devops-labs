#!/bin/bash
set -euo pipefail
mkdir -p /home/user/profile.d
echo "export APP_ENV=staging" > /home/user/profile.d/app.sh
