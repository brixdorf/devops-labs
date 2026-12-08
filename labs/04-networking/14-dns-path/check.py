import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Trace DNS Resolution Path completed')
def _():
 r=subprocess.run(["bash","-lc","diff -u <(printf '%s\\n' stub recursive root tld authoritative) /home/user/dns-path.txt"],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Trace DNS Resolution Path completed'
c.run()
