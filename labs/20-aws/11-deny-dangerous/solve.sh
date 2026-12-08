#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"iam","control":"deny-dangerous","validated":true}
EOF
