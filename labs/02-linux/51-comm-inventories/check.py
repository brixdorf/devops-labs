import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Compare Sorted Inventories passed')
def _():
    command = "diff -u <(printf '%s\\n' cache02 worker02) /home/user/missing.txt"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Compare Sorted Inventories passed'

c.run()
