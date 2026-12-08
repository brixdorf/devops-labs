#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"capstone","control":"production-readiness","validated":true}
EOF
