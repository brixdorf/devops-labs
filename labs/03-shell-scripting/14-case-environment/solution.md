# Complete solution

```bash
cat > /home/user/environment.sh <<'EOF'
#!/bin/bash
case ${1-} in dev) echo https://dev.api;; stage) echo https://stage.api;; prod) echo https://api;; *) echo unsupported; exit 2;; esac
EOF
chmod +x /home/user/environment.sh
```
