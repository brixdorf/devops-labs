import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Match Ports to Processes completed')
def _():
 r=subprocess.run(["bash","-lc","grep -qx 'process=python3 pid=4242' /home/user/port-process.txt"],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Match Ports to Processes completed'
c.run()
