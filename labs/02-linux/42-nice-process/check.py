import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Start a Low Priority Job passed')
def _():
    command = 'pid=$(cat /home/user/low.pid); kill -0 "$pid" && test "$(ps -o ni= -p "$pid" | tr -d \' \')" = 10'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Start a Low Priority Job passed'

c.run()
