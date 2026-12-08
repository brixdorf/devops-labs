#!/bin/bash
set -euo pipefail
find /home/user/scripts -type f -name "*.sh" -exec chmod 750 {} +
