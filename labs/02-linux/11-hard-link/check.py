import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create a Hard Link passed')
def _():
    command = 'test /home/user/data/app.db -ef /home/user/data/current.db && test "$(stat -c %h /home/user/data/app.db)" -ge 2'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Create a Hard Link passed'

c.run()
