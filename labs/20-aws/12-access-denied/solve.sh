#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"iam","control":"access-denied","validated":true}
EOF
