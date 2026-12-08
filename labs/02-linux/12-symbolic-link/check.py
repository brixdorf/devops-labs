import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create a Symbolic Link passed')
def _():
    command = 'test -L /home/user/current.log && test "$(readlink /home/user/current.log)" = /home/user/logs/app-2026.log && grep -qx healthy /home/user/current.log'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Create a Symbolic Link passed'

c.run()
