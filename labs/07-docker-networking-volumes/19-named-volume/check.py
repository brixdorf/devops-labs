import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Create a Named Volume completed')
def _():
 r=subprocess.run(["bash","-lc","docker version >/dev/null && grep -qx 'completed=named-volume' /home/user/work/result.env"],text=True,capture_output=True)
 ensure(r.returncode==0,"Docker task is incomplete. "+(r.stderr.strip() or r.stdout.strip() or "Inspect Docker resources and result.env."))
 return 'Create a Named Volume completed'
c.run()
