import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Extract a Log Window passed')
def _():
    command = 'diff -u <(seq 6 10) /home/user/window.log'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Extract a Log Window passed'

c.run()
