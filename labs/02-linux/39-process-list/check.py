import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Record a Process Snapshot passed')
def _():
    command = 'test -s /home/user/processes.txt && head -1 /home/user/processes.txt | grep -q UID && grep -q user /home/user/processes.txt'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Record a Process Snapshot passed'

c.run()
