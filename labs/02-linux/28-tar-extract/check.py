import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Extract an Archive passed')
def _():
    command = 'test -f /home/user/extracted/package/readme.txt && grep -qx package-ok /home/user/extracted/package/readme.txt'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Extract an Archive passed'

c.run()
