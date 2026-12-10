import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create a Cron Schedule File passed')
def _():
    command = "grep -qx '30 2 \\* \\* \\* /usr/local/bin/backup' /home/user/nightly.cron"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Create a Cron Schedule File passed'

c.run()
