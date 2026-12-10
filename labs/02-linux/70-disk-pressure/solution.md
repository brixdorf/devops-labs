# Complete solution

```bash
find /home/user/pressure -type f -name '*.cache' -mtime +7 -delete
du -sh /home/user/pressure > /home/user/pressure-after.txt
```
