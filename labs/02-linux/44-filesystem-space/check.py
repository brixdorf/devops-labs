import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Report Filesystem Space passed')
def _():
    command = 'test "$(wc -l < /home/user/df-report.txt)" -ge 2 && head -1 /home/user/df-report.txt | grep -q Filesystem'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Report Filesystem Space passed'

c.run()
