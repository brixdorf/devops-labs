# Complete solution

```bash
cat > /home/user/worker.sh <<'EOF'
#!/bin/bash
cleanup(){ rm -f /home/user/worker.state; echo shutdown >> /home/user/worker.log; exit 0; }
trap cleanup TERM INT
echo running > /home/user/worker.state
while :; do sleep 1; done
EOF
chmod +x /home/user/worker.sh
```
