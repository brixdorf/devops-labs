#!/bin/bash
set -euo pipefail
mkdir -p /home/user/profile.d
echo "export PATH=/opt/tools/bin:\$PATH" > /home/user/profile.d/tools.sh
