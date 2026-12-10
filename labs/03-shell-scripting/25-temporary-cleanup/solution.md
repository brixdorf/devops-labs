# Complete solution

```bash
cat > /home/user/temp-process.sh <<'EOF'
#!/bin/bash
set -e
tmp=$(mktemp /tmp/lab-temp.XXXXXX)
trap 'rm -f "$tmp"' EXIT
tr '[:lower:]' '[:upper:]' < "$1" > "$tmp"
mv "$tmp" "$2"
EOF
chmod +x /home/user/temp-process.sh
```
