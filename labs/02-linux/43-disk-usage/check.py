import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Report Directory Usage passed')
def _():
    command = "grep -Eq '^[0-9.]+[KMG]?[[:space:]]+/home/user/data-usage$' /home/user/du-report.txt"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Report Directory Usage passed'

c.run()
