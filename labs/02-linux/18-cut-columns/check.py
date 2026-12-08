import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Extract User Names passed')
def _():
    command = "diff -u <(printf '%s\\n' alice bob deploy) /home/user/usernames.txt"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Extract User Names passed'

c.run()
