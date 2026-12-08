import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Define SLIs and SLOs completed')
def _():
    result = subprocess.run(["bash", "-lc", "python3 - <<'PY2'\nimport yaml\nd=yaml.safe_load(open('/home/user/reliability.yaml')); assert d['window']=='30d'; assert d['slis']['availability']['target']==99.9; assert d['slis']['latency']=={'percentile':'p95','target':'500ms'}\nPY2"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Define SLIs and SLOs completed'

c.run()
