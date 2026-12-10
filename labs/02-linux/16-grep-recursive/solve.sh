#!/bin/bash
set -euo pipefail
grep -rl "debug=true" /home/user/etc-sim | sort > /home/user/debug-files.txt
