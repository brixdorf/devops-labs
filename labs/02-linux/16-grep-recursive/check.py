import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Search Configurations Recursively passed')
def _():
    command = "diff -u <(printf '%s\\n' /home/user/etc-sim/app/a.conf /home/user/etc-sim/worker.conf) /home/user/debug-files.txt"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Search Configurations Recursively passed'

c.run()
