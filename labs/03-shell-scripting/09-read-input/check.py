import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Validate Interactive Input works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'test "$(printf \'YES\\n\' | /home/user/confirm.sh)" = confirmed; printf \'no\\n\' | /home/user/confirm.sh >/tmp/c; test $? -eq 1 && grep -qx cancelled /tmp/c'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Validate Interactive Input works as specified'

c.run()
