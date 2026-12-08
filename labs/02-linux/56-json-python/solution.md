# Complete solution

```bash
python3 - <<"PY2"
import json
d=json.load(open("/home/user/app.json"))
open("/home/user/port.txt","w").write(str(d["service"]["port"])+"\n")
PY2
```

Verify the resulting state before submitting.
