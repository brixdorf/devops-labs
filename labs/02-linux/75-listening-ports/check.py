import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Find Listening Ports completed')
def _():
    result = subprocess.run(["bash", "-lc", 'grep -qx 18081 /home/user/listening-port.txt'], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Find Listening Ports completed'

c.run()
