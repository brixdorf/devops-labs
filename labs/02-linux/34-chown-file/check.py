import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Change File Ownership passed')
def _():
    command = 'test "$(stat -c %U:%G /home/user/service.log)" = nobody:nogroup'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Change File Ownership passed'

c.run()
