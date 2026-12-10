import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Diagnose a Broken Web Service completed')
def _():
    result = subprocess.run(["bash", "-lc", 'grep -qx ENDPOINT=http://127.0.0.1:18082 /home/user/client.env && grep -qx web-ok /home/user/web-check.txt'], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Diagnose a Broken Web Service completed'

c.run()
