#!/bin/bash
set -euo pipefail
rm -f /home/user/answer.json
cat > /home/user/input.json <<'EOF'
{"lab":"aws-production-readiness","domain":"capstone","offline":true}
EOF
