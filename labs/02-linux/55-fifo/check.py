import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create a Named Pipe passed')
def _():
    command = 'test -p /home/user/events.pipe'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Create a Named Pipe passed'

c.run()
