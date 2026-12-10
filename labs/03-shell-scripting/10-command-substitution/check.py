import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Use Command Substitution works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'diff -u <(printf \'host=%s\\ndate=%s\\n\' "$(hostname -s)" "$(date -u +%F)") <(/home/user/build-info.sh)'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Use Command Substitution works as specified'

c.run()
