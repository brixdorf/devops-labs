import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Build a Rollback Plan completed')
def _():
    result = subprocess.run(["bash", "-lc", "python3 - <<'PY2'\nimport yaml\nd=yaml.safe_load(open('/home/user/rollback.yaml')); assert d['triggers']==['error-rate-above-5-percent','p95-latency-above-500ms']; assert d['action']=='restore-previous-version'; assert d['verification']=='smoke-test'\nPY2"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Build a Rollback Plan completed'

c.run()
