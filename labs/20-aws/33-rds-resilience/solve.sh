#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"data","control":"rds-resilience","validated":true}
EOF
