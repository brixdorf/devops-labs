# Complete solution

```bash
cat > /home/user/service-functions.sh <<'EOF'
#!/bin/bash
service_exists(){ local name=$1 file=$2; grep -qxF "$name" "$file" >/dev/null; }
EOF
chmod +x /home/user/service-functions.sh
```
