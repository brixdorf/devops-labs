import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Define DORA Metrics completed')
def _():
    command = 'test "$(wc -l < /home/user/dora-metrics.txt)" -eq 4 && grep -qx \'deployment-frequency=weekly\' /home/user/dora-metrics.txt && grep -qx \'lead-time=2-days\' /home/user/dora-metrics.txt && grep -qx \'change-failure-rate=10-percent\' /home/user/dora-metrics.txt && grep -qx \'mttr=4-hours\' /home/user/dora-metrics.txt'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Define DORA Metrics completed'

c.run()
