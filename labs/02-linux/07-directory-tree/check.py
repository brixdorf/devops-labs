import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Build a Release Directory Tree passed')
def _():
    command = 'test -d /home/user/release/bin && test -d /home/user/release/config && test -d /home/user/release/logs && test -d /home/user/release/docs'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Build a Release Directory Tree passed'

c.run()
