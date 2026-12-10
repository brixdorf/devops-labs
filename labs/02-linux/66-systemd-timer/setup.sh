#!/bin/bash
set -euo pipefail
mkdir -p /home/user/sandbox-root/etc/systemd/system; rm -f /home/user/sandbox-root/etc/systemd/system/cleanup.{service,timer}
