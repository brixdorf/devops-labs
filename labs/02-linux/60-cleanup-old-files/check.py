import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Delete Old Cache Files passed')
def _():
    command = 'test ! -e /home/user/cache/old.cache && test -f /home/user/cache/new.cache'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Delete Old Cache Files passed'

c.run()
