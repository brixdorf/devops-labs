#!/bin/bash
set -euo pipefail
mkdir -p /home/user/data-dir; echo x > /home/user/app.conf; chmod 644 /home/user/app.conf; rm -f /home/user/validate-paths.sh
