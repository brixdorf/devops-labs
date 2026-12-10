import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Move and Rename an Artifact passed')
def _():
    command = 'test -f /home/user/releases/app-v1.bin && test ! -e /home/user/incoming/build.tmp && grep -qx build-42 /home/user/releases/app-v1.bin'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Move and Rename an Artifact passed'

c.run()
