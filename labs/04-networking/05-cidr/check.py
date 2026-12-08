import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Understand IPv4 CIDR completed')
def _():
 r=subprocess.run(["bash","-lc","diff -u <(printf '%s\\n' network=192.168.10.0 broadcast=192.168.10.255 usable_hosts=254) /home/user/cidr.txt"],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Understand IPv4 CIDR completed'
c.run()
