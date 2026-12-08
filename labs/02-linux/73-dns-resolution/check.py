import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Test DNS Resolution completed')
def _():
    result = subprocess.run(["bash", "-lc", "grep -Eq '^10\\.20\\.30\\.40[[:space:]]+app\\.internal$' /home/user/dns-result.txt"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Test DNS Resolution completed'

c.run()
