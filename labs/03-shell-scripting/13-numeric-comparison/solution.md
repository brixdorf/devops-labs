# Complete solution

```bash
cat > /home/user/classify-usage.sh <<'EOF'
#!/bin/bash
[[ $# -eq 1 && $1 =~ ^[0-9]+$ && $1 -le 100 ]] || exit 2
if (( $1 >= 90 )); then echo CRITICAL; elif (( $1 >= 80 )); then echo WARNING; else echo OK; fi
EOF
chmod +x /home/user/classify-usage.sh
```
