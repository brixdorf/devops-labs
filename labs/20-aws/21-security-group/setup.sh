#!/bin/bash
set -euo pipefail
rm -f /home/user/answer.json
cat > /home/user/input.json <<'EOF'
{"lab":"aws-security-group","domain":"compute","offline":true}
EOF
