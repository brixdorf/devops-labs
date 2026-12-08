import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Copy a Configuration Backup passed')
def _():
    command = 'test -f /home/user/backup/app.conf && cmp -s /home/user/source/app.conf /home/user/backup/app.conf && test "$(stat -c %a /home/user/backup/app.conf)" = 640 && test "$(stat -c %Y /home/user/backup/app.conf)" = "$(stat -c %Y /home/user/source/app.conf)"'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Copy a Configuration Backup passed'

c.run()
