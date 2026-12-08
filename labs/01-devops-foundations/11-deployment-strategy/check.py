import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Choose a Deployment Strategy completed')
def _():
    result = subprocess.run(["bash", "-lc", "python3 - <<'PY2'\nimport yaml\nd=yaml.safe_load(open('/home/user/deployment.yaml')); assert d=={'strategy':'blue-green','steps':['health-check','traffic-switch','rollback']}\nPY2"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Choose a Deployment Strategy completed'

c.run()
