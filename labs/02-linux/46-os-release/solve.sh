#!/bin/bash
set -euo pipefail
grep -E "^(ID|VERSION_ID)=" /etc/os-release > /home/user/os.txt
