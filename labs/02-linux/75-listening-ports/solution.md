# Complete solution

```bash
python3 - <<'PY2'
port=18081
found=False
for line in open('/proc/net/tcp').read().splitlines()[1:]:
 if int(line.split()[1].split(':')[1],16)==port and line.split()[3]=='0A': found=True
assert found
open('/home/user/listening-port.txt','w').write(str(port)+'\n')
PY2
```
