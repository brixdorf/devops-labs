import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Analyze a Traffic Capture completed')
def _():
 r=subprocess.run(["bash","-lc",'grep -qx http_requests=2 /home/user/traffic.txt && grep -qx unique_sources=2 /home/user/traffic.txt'],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Analyze a Traffic Capture completed'
c.run()
