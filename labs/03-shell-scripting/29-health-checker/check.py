import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Check Multiple Service Endpoints works as specified')
def _():
    r = subprocess.run(["bash", "-lc", "/home/user/health-check.sh /home/user/endpoints.csv >/tmp/h; test $? -eq 1 && grep -qx 'worker FAIL' /tmp/h && grep -qx 'passed=2 failed=1' /tmp/h; /home/user/health-check.sh /home/user/all-good.csv >/tmp/g && grep -qx 'passed=2 failed=0' /tmp/g"], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Check Multiple Service Endpoints works as specified'

c.run()
