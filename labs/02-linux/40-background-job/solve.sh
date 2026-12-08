#!/bin/bash
set -euo pipefail
sleep 300 &
echo $! > /home/user/sleep.pid
