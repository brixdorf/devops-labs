#!/bin/bash
set -euo pipefail
kill "$(cat /home/user/stale.pid)"
sleep 1
