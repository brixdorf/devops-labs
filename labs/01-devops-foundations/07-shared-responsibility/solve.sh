#!/bin/bash
set -euo pipefail
cat > /home/user/responsibility.csv <<'EOF'
activity,owner
application-code,Development
platform-reliability,Operations
pipeline,Shared
incident-review,Shared
EOF
