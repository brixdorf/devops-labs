#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"s3","control":"s3-website","validated":true}
EOF
