#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"observability","control":"cloudwatch-alarm","validated":true}
EOF
