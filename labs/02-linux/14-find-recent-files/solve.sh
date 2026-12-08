#!/bin/bash
set -euo pipefail
find /home/user/configs -type f -name "*.conf" -mtime -1 | sort > /home/user/recent-configs.txt
