# Complete solution

```bash
cat > /home/user/confirm.sh <<'EOF'
#!/bin/bash
IFS= read -r answer
case ${answer,,} in yes) echo confirmed;; *) echo cancelled; exit 1;; esac
EOF
chmod +x /home/user/confirm.sh
```
