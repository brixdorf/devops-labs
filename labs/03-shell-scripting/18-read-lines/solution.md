# Complete solution

```bash
cat > /home/user/inventory.sh <<'EOF'
#!/bin/bash
while IFS= read -r line || [[ -n $line ]]; do [[ -n $line ]] && printf 'item=%s\n' "$line"; done < "$1"
EOF
chmod +x /home/user/inventory.sh
```
