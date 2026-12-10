import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Run a Deployment Preflight works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'free=$(df -Pm /home/user | awk \'NR==2{print $4}\'); /home/user/preflight.sh /home/user/deploy.env $free 8080 >/tmp/p && grep -qx \'READY\' /tmp/p && grep -qx \'config PASS\' /tmp/p; /home/user/preflight.sh /home/user/missing 999999999 70000 >/tmp/f; test $? -eq 1 && grep -qx BLOCKED /tmp/f && test "$(grep -c FAIL /tmp/f)" -ge 3'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Run a Deployment Preflight works as specified'

c.run()
