import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Delete Listed Temporary Files passed')
def _():
    command = 'test ! -e /home/user/tmp/a.tmp && test ! -e /home/user/tmp/b.tmp && test -f /home/user/tmp/keep.dat'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Delete Listed Temporary Files passed'

c.run()
