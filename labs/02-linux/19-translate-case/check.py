import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Normalize Environment Names passed')
def _():
    command = "diff -u <(printf '%s\\n' development staging production) /home/user/environments.lower"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Normalize Environment Names passed'

c.run()
