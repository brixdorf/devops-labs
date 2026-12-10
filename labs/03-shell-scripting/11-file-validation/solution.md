# Complete solution

```bash
cat > /home/user/validate-paths.sh <<'EOF'
#!/bin/bash
[[ $# -eq 2 && -f $1 && -r $1 && -d $2 && -w $2 ]] || exit 1
echo ready
EOF
chmod +x /home/user/validate-paths.sh
```
