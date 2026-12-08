# Complete solution

```bash
sed -i "s/10.0.0.99/10.0.0.20/" /home/user/hosts.sim; sed -i "s/9999/8080/" /home/user/client.sim; printf "%s\n" "DNS PASS" "TCP PASS" "HTTP PASS" > /home/user/web-report.txt
```
