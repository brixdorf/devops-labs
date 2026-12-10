import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Calculate an Error Budget completed')
def _():
    command = 'set -a; source /home/user/slo.env; set +a; test "$SLO_PERCENT" = 99.9 && test "$WINDOW_DAYS" = 30 && test "$ERROR_BUDGET_MINUTES" = 43.2 && test "$POLICY" = freeze-risky-releases-when-exhausted'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Calculate an Error Budget completed'

c.run()
