# Complete solution

```bash
echo ENDPOINT=http://127.0.0.1:18082 > /home/user/client.env
python3 - <<'PY2'
import urllib.request
assert urllib.request.urlopen('http://127.0.0.1:18082',timeout=2).status==200
open('/home/user/web-check.txt','w').write('web-ok\n')
PY2
```
