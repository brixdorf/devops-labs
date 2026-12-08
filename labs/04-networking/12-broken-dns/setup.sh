#!/bin/bash
set -euo pipefail
printf '%s\n' 'nameserver 127.0.0.9' 'search wrong.example' > /home/user/resolv.conf
