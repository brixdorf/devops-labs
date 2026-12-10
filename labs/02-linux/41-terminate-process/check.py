import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Terminate a Stale Process passed')
def _():
    command = 'pid=$(cat /home/user/stale.pid); ! kill -0 "$pid" 2>/dev/null'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Terminate a Stale Process passed'

c.run()
