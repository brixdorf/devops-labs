# Complete solution

```bash
cat > /home/user/sandbox-root/etc/systemd/system/cleanup.service <<'EOF'
[Unit]
Description=Cleanup
[Service]
Type=oneshot
ExecStart=/usr/local/bin/cleanup
EOF
cat > /home/user/sandbox-root/etc/systemd/system/cleanup.timer <<'EOF'
[Unit]
Description=Daily cleanup
[Timer]
OnCalendar=daily
Persistent=true
[Install]
WantedBy=timers.target
EOF
```
