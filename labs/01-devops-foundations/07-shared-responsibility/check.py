import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create a Shared Responsibility Matrix completed')
def _():
    command = 'test "$(wc -l < /home/user/responsibility.csv)" -eq 5 && grep -qx \'activity,owner\' /home/user/responsibility.csv && grep -qx \'application-code,Development\' /home/user/responsibility.csv && grep -qx \'platform-reliability,Operations\' /home/user/responsibility.csv && grep -qx \'pipeline,Shared\' /home/user/responsibility.csv && grep -qx \'incident-review,Shared\' /home/user/responsibility.csv'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Create a Shared Responsibility Matrix completed'

c.run()
