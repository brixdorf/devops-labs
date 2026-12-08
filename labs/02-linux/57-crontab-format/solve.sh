#!/bin/bash
set -euo pipefail
echo "30 2 * * * /usr/local/bin/backup" > /home/user/nightly.cron
