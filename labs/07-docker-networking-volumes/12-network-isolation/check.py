import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Isolate Application Networks completed')
def _():
 r=subprocess.run(["bash","-lc","docker version >/dev/null && grep -qx 'completed=network-isolation' /home/user/work/result.env"],text=True,capture_output=True)
 ensure(r.returncode==0,"Docker task is incomplete. "+(r.stderr.strip() or r.stdout.strip() or "Inspect Docker resources and result.env."))
 return 'Isolate Application Networks completed'
c.run()
