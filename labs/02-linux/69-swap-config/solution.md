# Complete solution

```bash
dd if=/dev/zero of=/home/user/sandbox-root/swapfile bs=1M count=1 status=none
chmod 600 /home/user/sandbox-root/swapfile
echo '/swapfile none swap sw 0 0' >> /home/user/sandbox-root/etc/fstab
```
