#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"iam","control":"permission-boundary","validated":true}
EOF
