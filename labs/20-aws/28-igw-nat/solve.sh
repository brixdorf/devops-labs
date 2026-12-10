#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"vpc","control":"igw-nat","validated":true}
EOF
