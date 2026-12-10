import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Document an Incident Lifecycle completed')
def _():
    command = "diff -u <(printf '%s\n' Detect Triage Mitigate Recover Review Improve) /home/user/incident-lifecycle.txt"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Document an Incident Lifecycle completed'

c.run()
