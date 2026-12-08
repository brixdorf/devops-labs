import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Rotate a Log Manually passed')
def _():
    command = 'test -s /home/user/service/app.log.1 && test ! -s /home/user/service/app.log && grep -qx old-entry /home/user/service/app.log.1'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Rotate a Log Manually passed'

c.run()
