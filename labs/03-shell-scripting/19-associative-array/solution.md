# Complete solution

```bash
cat > /home/user/service-port.sh <<'EOF'
#!/bin/bash
declare -A ports=([api]=8080 [metrics]=9090 [web]=80)
[[ -n ${ports[${1-}]+x} ]] || { echo unknown; exit 1; }
echo "${ports[$1]}"
EOF
chmod +x /home/user/service-port.sh
```
