import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Inspect Network Interfaces completed')
def _():
    result = subprocess.run(["bash", "-lc", 'grep -Eq \'^lo,(unknown|up)$\' /home/user/interfaces.csv && test "$(wc -l < /home/user/interfaces.csv)" -ge 1'], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Inspect Network Interfaces completed'

c.run()
