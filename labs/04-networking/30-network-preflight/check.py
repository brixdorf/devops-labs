import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Run a Network Preflight completed')
def _():
 r=subprocess.run(["bash","-lc",'test "$(/home/user/network-preflight.sh 127.0.0.1 18300)" = READY; /home/user/network-preflight.sh bad_host 70000 >/tmp/pre; test $? -eq 1 && grep -qx BLOCKED /tmp/pre'],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Run a Network Preflight completed'
c.run()
