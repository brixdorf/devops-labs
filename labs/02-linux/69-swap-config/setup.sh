#!/bin/bash
set -euo pipefail
mkdir -p /home/user/sandbox-root/etc; echo '# simulated fstab' > /home/user/sandbox-root/etc/fstab; rm -f /home/user/sandbox-root/swapfile
