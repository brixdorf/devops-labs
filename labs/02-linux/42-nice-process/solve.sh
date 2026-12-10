#!/bin/bash
set -euo pipefail
nice -n 10 sleep 300 &
echo $! > /home/user/low.pid
