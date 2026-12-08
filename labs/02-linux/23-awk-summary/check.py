import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Sum Request Counts passed')
def _():
    command = 'grep -qx total=42 /home/user/requests.sum'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Sum Request Counts passed'

c.run()
