import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Run a Background Job passed')
def _():
    command = 'pid=$(cat /home/user/sleep.pid); kill -0 "$pid"; ps -p "$pid" -o comm= | grep -qx sleep'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Run a Background Job passed'

c.run()
