#!/bin/bash
set -euo pipefail
rm -f /home/user/answer.json
cat > /home/user/input.json <<'EOF'
{"lab":"aws-s3-least-privilege","domain":"iam","offline":true}
EOF
