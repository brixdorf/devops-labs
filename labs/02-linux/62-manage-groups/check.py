import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Manage Linux Groups completed')
def _():
    result = subprocess.run(["bash", "-lc", 'test "$(grep -cxF \'ops:x:1600:deploy\' /home/user/sandbox-root/etc/group)" -eq 1'], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Manage Linux Groups completed'

c.run()
