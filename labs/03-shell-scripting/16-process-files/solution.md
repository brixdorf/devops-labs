# Complete solution

```bash
cat > /home/user/archive-logs.sh <<'EOF'
#!/bin/bash
[[ -d ${1-} ]] || exit 1
find "$1" -maxdepth 1 -type f -name '*.log' -print0 | while IFS= read -r -d '' f; do mv -- "$f" "$f.archived"; done
EOF
chmod +x /home/user/archive-logs.sh
```
