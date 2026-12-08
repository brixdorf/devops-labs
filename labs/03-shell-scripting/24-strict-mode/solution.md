# Complete solution

```bash
cat > /home/user/strict-report.sh <<'EOF'
#!/bin/bash
set -euo pipefail
count=$(grep -c ERROR "$REPORT_SOURCE" || true)
echo "errors=$count"
EOF
chmod +x /home/user/strict-report.sh
```
