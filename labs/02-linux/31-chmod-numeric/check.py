import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Secure a Secret File passed')
def _():
    command = 'test "$(stat -c %a /home/user/secret.txt)" = 600'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Secure a Secret File passed'

c.run()
