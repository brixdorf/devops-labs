import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Remove Empty Staging Directories passed')
def _():
    command = 'test ! -e /home/user/staging/old && test -f /home/user/staging/keep/important.txt'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Remove Empty Staging Directories passed'

c.run()
