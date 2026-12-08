import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Compare Configuration Versions passed')
def _():
    command = "grep -q '^-PORT=8080' /home/user/app.patch && grep -q '^+PORT=9090' /home/user/app.patch"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Compare Configuration Versions passed'

c.run()
