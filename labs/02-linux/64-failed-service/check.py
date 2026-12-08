import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Diagnose a Failed Service completed')
def _():
    result = subprocess.run(["bash", "-lc", 'grep -qx root-cause=permission-denied-config /home/user/diagnosis.txt && test "$(stat -c %a /home/user/demo/app.conf)" = 640'], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Diagnose a Failed Service completed'

c.run()
