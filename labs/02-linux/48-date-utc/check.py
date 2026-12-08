import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Record UTC Time passed')
def _():
    command = 'test "$(cat /home/user/utc-date.txt)" = "$(date -u +%F)"'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Record UTC Time passed'

c.run()
