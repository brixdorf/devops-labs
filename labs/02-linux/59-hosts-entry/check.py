import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Add a Hosts Entry passed')
def _():
    command = 'test "$(grep -cxF \'10.10.0.15 api.internal\' /home/user/hosts)" -eq 1'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Add a Hosts Entry passed'

c.run()
