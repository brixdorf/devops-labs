# Complete solution

```bash
cat > /home/user/build-info.sh <<'EOF'
#!/bin/bash
host=$(hostname -s)
day=$(date -u +%F)
printf 'host=%s\ndate=%s\n' "$host" "$day"
EOF
chmod +x /home/user/build-info.sh
```
