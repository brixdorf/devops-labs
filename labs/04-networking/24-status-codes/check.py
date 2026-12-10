import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Classify HTTP Status Codes completed')
def _():
 r=subprocess.run(["bash","-lc","diff -u <(printf '%s\\n' '200=success' '301=redirect' '404=client-error' '503=server-error') /home/user/statuses.txt"],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Classify HTTP Status Codes completed'
c.run()
