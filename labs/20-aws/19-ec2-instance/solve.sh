#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"compute","control":"ec2-instance","validated":true}
EOF
