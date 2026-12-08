#!/bin/bash
set -euo pipefail
printf 'data\n' > /home/user/full.txt; : > /home/user/empty.txt; rm -f /home/user/check-file.sh
