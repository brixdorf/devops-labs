import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Configure Sudo Access completed')
def _():
    result = subprocess.run(["bash", "-lc", 'grep -qxF \'deploy ALL=(root) NOPASSWD: /bin/systemctl restart demo.service\' /home/user/sandbox-root/etc/sudoers.d/deploy && test "$(stat -c %a /home/user/sandbox-root/etc/sudoers.d/deploy)" = 440'], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Configure Sudo Access completed'

c.run()
