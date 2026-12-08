# Complete solution

```bash
grep -c 'HTTP GET' /home/user/capture.log > /home/user/http-count.txt
awk '{print $1}' /home/user/capture.log | sort -u > /home/user/source-ips.txt
```
