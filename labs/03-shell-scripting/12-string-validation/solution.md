# Complete solution

```bash
cat > /home/user/validate-name.sh <<'EOF'
#!/bin/bash
[[ $# -eq 1 && -n $1 && $1 =~ ^[a-z][a-z0-9-]*$ ]] || exit 1
echo valid
EOF
chmod +x /home/user/validate-name.sh
```
