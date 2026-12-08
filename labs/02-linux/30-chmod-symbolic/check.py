import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Set Script Permissions passed')
def _():
    command = 'test "$(stat -c %a /home/user/deploy.sh)" = 750'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Set Script Permissions passed'

c.run()
