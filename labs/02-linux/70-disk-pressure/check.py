import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Troubleshoot Disk Pressure completed')
def _():
    result = subprocess.run(["bash", "-lc", "test ! -e /home/user/pressure/old.cache && test -f /home/user/pressure/new.cache && test -f /home/user/pressure/database.dat && grep -q '/home/user/pressure$' /home/user/pressure-after.txt"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Troubleshoot Disk Pressure completed'

c.run()
