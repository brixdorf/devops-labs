import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Extract OS Identity passed')
def _():
    command = 'grep -q \'^ID=\' /home/user/os.txt && grep -q \'^VERSION_ID=\' /home/user/os.txt && test "$(wc -l < /home/user/os.txt)" -eq 2'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Extract OS Identity passed'

c.run()
