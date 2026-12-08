#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"vpc","control":"route-tables","validated":true}
EOF
