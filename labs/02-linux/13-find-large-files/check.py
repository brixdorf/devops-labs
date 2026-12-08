import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Find Large Log Files passed')
def _():
    command = "diff -u <(printf '%s\\n' /home/user/audit/api.log /home/user/audit/nested/db.log) /home/user/large-logs.txt"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Find Large Log Files passed'

c.run()
