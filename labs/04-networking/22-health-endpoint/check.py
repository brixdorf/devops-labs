import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Test a Health Endpoint completed')
def _():
 r=subprocess.run(["bash","-lc",'grep -qx healthy /home/user/health.txt'],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Test a Health Endpoint completed'
c.run()
