import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Compare Hosts and DNS completed')
def _():
 r=subprocess.run(["bash","-lc",'test -s /home/user/hosts-answer.txt && grep -q localhost /home/user/hosts-answer.txt'],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Compare Hosts and DNS completed'
c.run()
