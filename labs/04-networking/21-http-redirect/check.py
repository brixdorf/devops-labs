import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Follow HTTP Redirects completed')
def _():
 r=subprocess.run(["bash","-lc","diff -u <(printf '%s\\n' final_url=https://site/app status=200) /home/user/redirect.txt"],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Follow HTTP Redirects completed'
c.run()
