#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"iam","control":"s3-least-privilege","validated":true}
EOF
