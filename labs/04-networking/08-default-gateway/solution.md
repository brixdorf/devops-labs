# Complete solution

```bash
awk '$2=="00000000"{print "interface="$1; print "gateway_hex="$3; exit}' /proc/net/route > /home/user/default-route.txt
```
