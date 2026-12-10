#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"iam","control":"trust-policy","validated":true}
EOF
