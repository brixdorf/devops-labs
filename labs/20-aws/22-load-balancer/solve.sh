#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"compute","control":"load-balancer","validated":true}
EOF
