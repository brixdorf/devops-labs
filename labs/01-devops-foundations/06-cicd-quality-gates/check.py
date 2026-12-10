import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Design CI/CD Quality Gates completed')
def _():
    command = "python3 - <<'PY2'\nimport yaml\np='/home/user/pipeline-gates.yaml'; d=yaml.safe_load(open(p)); assert d['stages']==['lint','unit-test','security-scan','build','deploy-staging','integration-test','approval','deploy-production']; assert d['production_requires_approval'] is True\nPY2"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Design CI/CD Quality Gates completed'

c.run()
