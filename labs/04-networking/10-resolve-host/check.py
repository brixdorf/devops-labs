import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Resolve a Hostname completed')
def _():
 r=subprocess.run(["bash","-lc",'test -s /home/user/resolution.txt && grep -q localhost /home/user/resolution.txt'],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Resolve a Hostname completed'
c.run()
