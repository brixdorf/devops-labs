#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"compute","control":"security-group","validated":true}
EOF
