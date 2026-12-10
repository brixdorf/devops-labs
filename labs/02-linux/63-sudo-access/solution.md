# Complete solution

```bash
echo 'deploy ALL=(root) NOPASSWD: /bin/systemctl restart demo.service' > /home/user/sandbox-root/etc/sudoers.d/deploy
chmod 440 /home/user/sandbox-root/etc/sudoers.d/deploy
```
