#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"vpc","control":"subnets","validated":true}
EOF
