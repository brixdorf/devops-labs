import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Define Infrastructure as Code Controls completed')
def _():
    command = "diff -u <(printf '%s\n' version-controlled peer-reviewed automatically-tested plan-before-apply no-manual-drift) /home/user/iac-controls.txt"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Define Infrastructure as Code Controls completed'

c.run()
