import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Use Bash Strict Mode works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'grep -qx \'set -euo pipefail\' /home/user/strict-report.sh && test "$(REPORT_SOURCE=/home/user/report.log /home/user/strict-report.sh)" = errors=2; env -u REPORT_SOURCE /home/user/strict-report.sh >/dev/null 2>&1; test $? -ne 0'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Use Bash Strict Mode works as specified'

c.run()
