# Configure Sudo Access

## Scenario

linux

## Tasks

1. Create `/home/user/sandbox-root/etc/sudoers.d/deploy`.
2. Add `deploy ALL=(root) NOPASSWD: /bin/systemctl restart demo.service`.
3. Set mode `440`.

## Expected outcome

All automated checks pass. Do not modify unrelated files.
