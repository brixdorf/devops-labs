import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Normalize a Host List passed')
def _():
    command = "diff -u <(printf '%s\\n' api01 db01 web01) /home/user/hosts.txt"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Normalize a Host List passed'

c.run()
