import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Update a Configuration Value passed')
def _():
    command = 'grep -qx PORT=9090 /home/user/service.env && grep -qx MODE=production /home/user/service.env && ! grep -q 8080 /home/user/service.env'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Update a Configuration Value passed'

c.run()
