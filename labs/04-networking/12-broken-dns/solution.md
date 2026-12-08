# Complete solution

```bash
sed -i 's/^nameserver.*/nameserver 10.0.0.53/; s/^search.*/search internal.example/' /home/user/resolv.conf
```
