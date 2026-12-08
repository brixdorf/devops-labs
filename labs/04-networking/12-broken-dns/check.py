import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Diagnose Broken DNS completed')
def _():
 r=subprocess.run(["bash","-lc","grep -qx 'nameserver 10.0.0.53' /home/user/resolv.conf && grep -qx 'search internal.example' /home/user/resolv.conf"],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Diagnose Broken DNS completed'
c.run()
