import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Validate an Environment File works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'test "$(/home/user/validate-env.sh /home/user/good.env)" = configuration-valid && ! /home/user/validate-env.sh /home/user/bad.env'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Validate an Environment File works as specified'

c.run()
