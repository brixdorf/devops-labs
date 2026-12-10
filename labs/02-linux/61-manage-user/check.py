import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create and Manage a User completed')
def _():
    result = subprocess.run(["bash", "-lc", 'test "$(grep -cxF \'appsvc:x:1501:1501:Application Service:/srv/app:/usr/sbin/nologin\' /home/user/sandbox-root/etc/passwd)" -eq 1 && test -d /home/user/sandbox-root/srv/app'], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Create and Manage a User completed'

c.run()
