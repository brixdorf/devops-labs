import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Record the Hostname passed')
def _():
    command = 'test "$(cat /home/user/hostname.txt)" = "$(hostname -s)"'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Record the Hostname passed'

c.run()
