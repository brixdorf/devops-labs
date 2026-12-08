# Complete solution

```bash
cat > /home/user/sandbox-root/etc/logrotate.d/demo <<'EOF'
/var/log/demo.log {
  weekly
  rotate 4
  compress
  missingok
  notifempty
}
EOF
```
