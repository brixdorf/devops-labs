import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Find the Default Gateway completed')
def _():
 r=subprocess.run(["bash","-lc","grep -q '^interface=.' /home/user/default-route.txt && grep -Eq '^gateway_hex=[0-9A-F]{8}$' /home/user/default-route.txt"],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Find the Default Gateway completed'
c.run()
