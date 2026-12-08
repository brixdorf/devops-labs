import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Inspect HTTP Headers completed')
def _():
 r=subprocess.run(["bash","-lc",'grep -Eq "^HTTP/.* 200" /home/user/headers.txt && grep -qi "^server:" /home/user/headers.txt'],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Inspect HTTP Headers completed'
c.run()
