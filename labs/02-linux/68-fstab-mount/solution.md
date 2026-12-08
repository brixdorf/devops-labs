# Complete solution

```bash
mkdir -p /home/user/sandbox-root/data
grep -qxF 'UUID=DATA-123 /data ext4 defaults,nofail 0 2' /home/user/sandbox-root/etc/fstab || echo 'UUID=DATA-123 /data ext4 defaults,nofail 0 2' >> /home/user/sandbox-root/etc/fstab
```
