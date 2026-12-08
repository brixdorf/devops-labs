# Complete solution

```bash
cat > /home/user/release-label.sh <<'EOF'
#!/bin/bash
if [[ $# -ne 1 ]]; then exit 2; fi
printf 'release=%s\n' "$1"
EOF
chmod +x /home/user/release-label.sh
```
