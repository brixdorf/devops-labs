# Complete solution

```bash
python3 - <<'PY2'
for x in open('/proc/net/tcp').read().splitlines()[1:]:
 p=x.split();
 if int(p[1].split(':')[1],16)==18160 and p[3]=='0A': open('/home/user/listener.txt','w').write('18160\n')
PY2
```
