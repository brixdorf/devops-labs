#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"compute","control":"autoscaling","validated":true}
EOF
