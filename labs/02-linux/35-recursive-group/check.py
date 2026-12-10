import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Change a Directory Group passed')
def _():
    command = 'test "$(find /home/user/teamdata ! -group users -print -quit)" = \'\''
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Change a Directory Group passed'

c.run()
