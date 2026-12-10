import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Inspect the Routing Table completed')
def _():
 r=subprocess.run(["bash","-lc",'cmp -s /proc/net/route /home/user/routes.txt'],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Inspect the Routing Table completed'
c.run()
