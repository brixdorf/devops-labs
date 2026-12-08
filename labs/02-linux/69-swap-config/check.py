import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Configure Persistent Swap completed')
def _():
    result = subprocess.run(["bash", "-lc", 'test "$(stat -c %s /home/user/sandbox-root/swapfile)" -eq 1048576 && test "$(stat -c %a /home/user/sandbox-root/swapfile)" = 600 && test "$(grep -cxF \'/swapfile none swap sw 0 0\' /home/user/sandbox-root/etc/fstab)" -eq 1'], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Configure Persistent Swap completed'

c.run()
