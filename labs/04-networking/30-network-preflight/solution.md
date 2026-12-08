# Complete solution

```bash
cat > /home/user/network-preflight.sh <<'EOF'
#!/bin/bash
host=${1-}; port=${2-}; failed=0
[[ $host =~ ^[A-Za-z0-9.-]+$ ]] || failed=1
[[ $port =~ ^[0-9]+$ ]] && ((port>=1 && port<=65535)) || failed=1
if ((failed==0)); then python3 - "$host" "$port" <<'PY2' || failed=1
import socket,sys
s=socket.create_connection((sys.argv[1],int(sys.argv[2])),2);s.close()
PY2
fi
((failed==0)) && echo READY || { echo BLOCKED; exit 1; }
EOF
chmod +x /home/user/network-preflight.sh
```
