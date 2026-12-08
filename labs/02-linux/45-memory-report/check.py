import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Record Memory Information passed')
def _():
    command = "grep -q '^Mem:' /home/user/memory.txt && grep -q '^Swap:' /home/user/memory.txt"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Record Memory Information passed'

c.run()
