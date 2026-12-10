# Complete solution

```bash
cat > /home/user/validate-env.sh <<'EOF'
#!/bin/bash
[[ -f ${1-} ]] || exit 1
for key in APP_ENV PORT LOG_LEVEL; do grep -Eq "^${key}=.+$" "$1" || exit 1; done
echo configuration-valid
EOF
chmod +x /home/user/validate-env.sh
```
