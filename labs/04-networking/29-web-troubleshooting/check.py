import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Troubleshoot a Web Service End to End completed')
def _():
 r=subprocess.run(["bash","-lc",'grep -qx api.internal=10.0.0.20 /home/user/hosts.sim && grep -qx PORT=8080 /home/user/client.sim && diff -u <(printf "%s\\n" "DNS PASS" "TCP PASS" "HTTP PASS") /home/user/web-report.txt'],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Troubleshoot a Web Service End to End completed'
c.run()
