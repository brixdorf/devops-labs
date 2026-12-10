import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Diagnose a Firewall Block completed')
def _():
 r=subprocess.run(["bash","-lc",'grep -qx root_cause=firewall-drop /home/user/firewall-diagnosis.txt'],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Diagnose a Firewall Block completed'
c.run()
