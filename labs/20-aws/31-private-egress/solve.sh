#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"vpc","control":"private-egress","validated":true}
EOF
