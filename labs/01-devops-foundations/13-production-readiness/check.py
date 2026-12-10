import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create a Production Readiness Checklist completed')
def _():
    result = subprocess.run(["bash", "-lc", "diff -u <(printf '%s\\n' health-check resource-limits logs metrics alerts backup rollback runbook) /home/user/readiness.txt"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Create a Production Readiness Checklist completed'

c.run()
