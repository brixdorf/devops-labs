# Create a Systemd Service Unit

## Scenario

linux

## Tasks

1. Create `/home/user/sandbox-root/etc/systemd/system/demo.service`.
2. Include Unit, Service, and Install sections.
3. Use `ExecStart=/usr/local/bin/demo`, `Restart=on-failure`, `User=appsvc`, and `WantedBy=multi-user.target`.

## Expected outcome

All automated checks pass. Do not modify unrelated files.
