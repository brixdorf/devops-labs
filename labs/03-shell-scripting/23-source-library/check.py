import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Source a Shared Library works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'test "$(/home/user/normalize-env.sh \' Production \')" = production && grep -q \'^source /home/user/lib/common.sh$\' /home/user/normalize-env.sh'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Source a Shared Library works as specified'

c.run()
