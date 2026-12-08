import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Find a Listening Port completed')
def _():
 r=subprocess.run(["bash","-lc",'grep -qx 18160 /home/user/listener.txt'],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Find a Listening Port completed'
c.run()
