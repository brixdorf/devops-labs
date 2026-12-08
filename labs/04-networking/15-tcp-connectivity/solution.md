# Complete solution

```bash
python3 - <<'PY2'
import socket
s=socket.create_connection(('127.0.0.1',18150),2);s.close();open('/home/user/tcp.txt','w').write('reachable\n')
PY2
```
