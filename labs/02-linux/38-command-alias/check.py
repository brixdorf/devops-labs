import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create a Safe Listing Alias passed')
def _():
    command = "bash -ic 'source /home/user/aliases.sh; alias ll' 2>/dev/null | grep -q 'ls -alF'"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Create a Safe Listing Alias passed'

c.run()
