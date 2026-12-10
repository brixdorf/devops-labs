#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"vpc","control":"sg-nacl","validated":true}
EOF
