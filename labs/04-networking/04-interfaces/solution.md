# Complete solution

```bash
find /sys/class/net -mindepth 1 -maxdepth 1 -printf "%f\n" | sort > /home/user/interfaces.txt
```
