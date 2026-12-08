import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Read JSON Configuration passed')
def _():
    command = 'grep -qx 8088 /home/user/port.txt'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Read JSON Configuration passed'

c.run()
