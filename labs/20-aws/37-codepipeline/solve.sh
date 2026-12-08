#!/bin/bash
set -euo pipefail
cat > /home/user/answer.json <<'EOF'
{"service":"cicd","control":"codepipeline","validated":true}
EOF
