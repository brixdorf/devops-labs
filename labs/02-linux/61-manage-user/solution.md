# Complete solution

```bash
mkdir -p /home/user/sandbox-root/srv/app
grep -qxF 'appsvc:x:1501:1501:Application Service:/srv/app:/usr/sbin/nologin' /home/user/sandbox-root/etc/passwd || echo 'appsvc:x:1501:1501:Application Service:/srv/app:/usr/sbin/nologin' >> /home/user/sandbox-root/etc/passwd
```
