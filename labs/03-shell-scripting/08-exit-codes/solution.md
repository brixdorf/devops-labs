# Complete solution

```bash
cat > /home/user/check-file.sh <<'EOF'
#!/bin/bash
[[ -e $1 ]] || { echo MISSING; exit 2; }
[[ -s $1 && -r $1 ]] || { echo EMPTY; exit 1; }
echo OK
EOF
chmod +x /home/user/check-file.sh
```
