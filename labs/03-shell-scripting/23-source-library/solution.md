# Complete solution

```bash
mkdir -p /home/user/lib
cat > /home/user/lib/common.sh <<'EOF'
normalize(){ printf '%s' "$*" | xargs | tr '[:upper:]' '[:lower:]'; }
EOF
cat > /home/user/normalize-env.sh <<'EOF'
#!/bin/bash
source /home/user/lib/common.sh
normalize "$@"; echo
EOF
chmod +x /home/user/normalize-env.sh
```
