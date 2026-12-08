#!/bin/bash
set -euo pipefail
rm -rf /home/user/sandbox-root; mkdir -p /home/user/sandbox-root/etc; echo 'root:x:0:0:root:/root:/bin/bash' > /home/user/sandbox-root/etc/passwd
