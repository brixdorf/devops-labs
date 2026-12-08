#!/bin/bash
set -euo pipefail
diff -u /home/user/app.conf.old /home/user/app.conf.new > /home/user/app.patch || true
