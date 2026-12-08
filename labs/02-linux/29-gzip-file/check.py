import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Compress a Report passed')
def _():
    command = 'test -f /home/user/report.txt.gz && test ! -e /home/user/report.txt && gzip -cd /home/user/report.txt.gz | grep -qx quarterly-report'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Compress a Report passed'

c.run()
