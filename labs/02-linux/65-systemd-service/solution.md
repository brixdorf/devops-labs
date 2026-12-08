# Complete solution

```bash
cat > /home/user/sandbox-root/etc/systemd/system/demo.service <<'EOF'
[Unit]
Description=Demo Service
After=network.target
[Service]
Type=simple
User=appsvc
ExecStart=/usr/local/bin/demo
Restart=on-failure
[Install]
WantedBy=multi-user.target
EOF
```
