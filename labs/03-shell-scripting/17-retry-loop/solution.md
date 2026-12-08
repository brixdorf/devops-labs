# Complete solution

```bash
cat > /home/user/retry.sh <<'EOF'
#!/bin/bash
[[ ${1-} =~ ^[1-9][0-9]*$ && $# -ge 2 ]] || exit 2
max=$1; shift
for ((i=1;i<=max;i++)); do if "$@"; then echo "success attempt=$i"; exit 0; fi; done
echo failed; exit 1
EOF
chmod +x /home/user/retry.sh
```
