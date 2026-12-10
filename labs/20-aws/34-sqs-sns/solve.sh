#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"messaging","control":"sqs-sns","validated":true}
EOF
