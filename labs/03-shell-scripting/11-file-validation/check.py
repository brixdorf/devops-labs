import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Validate Files and Directories works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'test "$(/home/user/validate-paths.sh /home/user/app.conf /home/user/data-dir)" = ready && ! /home/user/validate-paths.sh /home/user/missing /home/user/data-dir'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Validate Files and Directories works as specified'

c.run()
