# Complete solution

```bash
cat > /home/user/deploy-args.sh <<'EOF'
#!/bin/bash
[[ $# -ge 2 ]] || exit 2
printf 'environment=%s\n' "$1"
shift
for p in "$@"; do printf 'package=%s\n' "$p"; done
EOF
chmod +x /home/user/deploy-args.sh
```
