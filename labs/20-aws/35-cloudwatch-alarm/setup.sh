#!/bin/bash
set -euo pipefail
rm -f /home/user/answer.json
cat > /home/user/input.json <<'EOF'
{"lab":"aws-cloudwatch-alarm","domain":"observability","offline":true}
EOF
