import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Select an Environment with Case works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'test "$(/home/user/environment.sh dev)" = https://dev.api && test "$(/home/user/environment.sh prod)" = https://api; /home/user/environment.sh qa >/tmp/u; test $? -eq 2 && grep -qx unsupported /tmp/u'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Select an Environment with Case works as specified'

c.run()
