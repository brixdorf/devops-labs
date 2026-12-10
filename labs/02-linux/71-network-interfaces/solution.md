# Complete solution

```bash
python3 - <<'PY2'
from pathlib import Path
out=[]
for p in sorted(Path('/sys/class/net').iterdir()):
 out.append(f"{p.name},{(p/'operstate').read_text().strip()}")
Path('/home/user/interfaces.csv').write_text('\n'.join(out)+'\n')
PY2
```
