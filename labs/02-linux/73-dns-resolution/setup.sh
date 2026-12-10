#!/bin/bash
set -euo pipefail
rm -f /home/user/dns-result.txt; test -w /etc/hosts && grep -v 'app.internal' /etc/hosts > /tmp/hosts.clean && cat /tmp/hosts.clean > /etc/hosts || true; echo '10.20.30.40 app.internal' >> /etc/hosts
