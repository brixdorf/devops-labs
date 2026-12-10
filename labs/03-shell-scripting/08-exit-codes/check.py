import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Return Meaningful Exit Codes works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'test "$(/home/user/check-file.sh /home/user/full.txt)" = OK; /home/user/check-file.sh /home/user/empty.txt >/tmp/e; test $? -eq 1 && grep -qx EMPTY /tmp/e; /home/user/check-file.sh /home/user/nope >/tmp/m; test $? -eq 2 && grep -qx MISSING /tmp/m'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Return Meaningful Exit Codes works as specified'

c.run()
