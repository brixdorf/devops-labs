import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Prioritize Automation Candidates completed')
def _():
    result = subprocess.run(["bash", "-lc", "python3 - <<'PY2'\nimport csv\nr=list(csv.DictReader(open('/home/user/automation.csv'))); assert [x['task'] for x in r]==['certificate-renewal','user-onboarding','monthly-report']; assert [x['priority'] for x in r]==['1','2','3']\nPY2"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Prioritize Automation Candidates completed'

c.run()
