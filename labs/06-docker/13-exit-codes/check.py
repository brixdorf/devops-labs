import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Understand Exit Codes completed')
def _():
 r=subprocess.run(["bash","-lc","docker version >/dev/null && grep -qx 'completed=exit-codes' /home/user/work/result.env"],text=True,capture_output=True)
 ensure(r.returncode==0,"Docker task is incomplete. "+(r.stderr.strip() or r.stdout.strip() or "Inspect Docker resources and result.env."))
 return 'Understand Exit Codes completed'
c.run()
