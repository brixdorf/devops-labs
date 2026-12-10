# Complete solution

```bash
grep -qxF 'ops:x:1600:deploy' /home/user/sandbox-root/etc/group || echo 'ops:x:1600:deploy' >> /home/user/sandbox-root/etc/group
```
