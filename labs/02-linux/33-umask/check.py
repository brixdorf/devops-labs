import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Apply a Secure Umask passed')
def _():
    command = 'test "$(stat -c %a /home/user/umask-demo.txt)" = 640'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Apply a Secure Umask passed'

c.run()
