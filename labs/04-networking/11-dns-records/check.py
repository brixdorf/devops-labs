import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Query DNS Record Types completed')
def _():
 r=subprocess.run(["bash","-lc","diff -u <(printf '%s\\n' A=10.10.0.20 CNAME=api.internal MX=10) /home/user/dns-records.txt"],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Query DNS Record Types completed'
c.run()
