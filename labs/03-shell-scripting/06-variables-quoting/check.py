import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Handle Variables and Quoting works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'test "$(/home/user/release-label.sh \'spring release\')" = \'release=spring release\' && /home/user/release-label.sh >/dev/null 2>&1; test $? -eq 2'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Handle Variables and Quoting works as specified'

c.run()
