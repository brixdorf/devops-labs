#!/bin/bash
set -euo pipefail
find /home/user/cache -type f -mtime +7 -delete
