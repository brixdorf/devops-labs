import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Inspect Network Interfaces completed')
def _():
 r=subprocess.run(["bash","-lc",'diff -u <(find /sys/class/net -mindepth 1 -maxdepth 1 -printf "%f\\n" | sort) /home/user/interfaces.txt'],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Inspect Network Interfaces completed'
c.run()
