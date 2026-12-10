# Complete solution

```bash
cat > /home/user/sandbox-root/etc/nftables.conf <<'EOF'
table inet filter {
 chain input {
  type filter hook input priority 0; policy drop;
  ct state established,related accept
  iif lo accept
  tcp dport 8080 accept
 }
}
EOF
```
