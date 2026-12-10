# Complete solution

```bash
printf 'http_requests=%s\nunique_sources=%s\n' "$(grep -c 'HTTP GET' /home/user/capture.txt)" "$(awk '{print $1}' /home/user/capture.txt | sort -u | wc -l)" > /home/user/traffic.txt
```
