import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Diagnose Wrong Application Port completed')
def _():
 r=subprocess.run(["bash","-lc",'grep -qx ENDPOINT=http://127.0.0.1:18230 /home/user/client.env && grep -qx web-ok /home/user/web.txt'],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Diagnose Wrong Application Port completed'
c.run()
