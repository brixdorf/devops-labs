import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Write and Display a Setting passed')
def _():
    command = 'grep -qx FEATURE_X=enabled /home/user/feature.env'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Write and Display a Setting passed'

c.run()
