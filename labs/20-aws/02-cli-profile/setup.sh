#!/bin/bash
set -euo pipefail
rm -f /home/user/answer.json
cat > /home/user/input.json <<'EOF'
{"lab":"aws-cli-profile","domain":"foundations","offline":true}
EOF
