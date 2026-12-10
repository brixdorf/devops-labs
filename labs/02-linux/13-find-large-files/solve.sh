#!/bin/bash
set -euo pipefail
find /home/user/audit -type f -name "*.log" -size +1k | sort > /home/user/large-logs.txt
