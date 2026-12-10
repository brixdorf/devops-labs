import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Calculate Subnet Boundaries completed')
def _():
 r=subprocess.run(["bash","-lc","diff -u <(printf '%s\\n' network=10.20.30.64 broadcast=10.20.30.95 first=10.20.30.65 last=10.20.30.94) /home/user/subnet.txt"],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Calculate Subnet Boundaries completed'
c.run()
