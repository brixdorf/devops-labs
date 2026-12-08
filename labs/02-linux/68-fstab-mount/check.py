import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Configure a Persistent Mount completed')
def _():
    result = subprocess.run(["bash", "-lc", 'test -d /home/user/sandbox-root/data && test "$(grep -cxF \'UUID=DATA-123 /data ext4 defaults,nofail 0 2\' /home/user/sandbox-root/etc/fstab)" -eq 1'], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Configure a Persistent Mount completed'

c.run()
