import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Analyze a Neighbor Table completed')
def _():
 r=subprocess.run(["bash","-lc","diff -u <(printf '%s\\n' 10.0.0.1 10.0.0.3) /home/user/reachable.txt"],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Analyze a Neighbor Table completed'
c.run()
