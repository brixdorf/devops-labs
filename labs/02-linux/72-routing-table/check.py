import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Inspect Routing completed')
def _():
    result = subprocess.run(["bash", "-lc", 'cmp -s /proc/net/route /home/user/routes.txt && head -1 /home/user/routes.txt | grep -q Iface'], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Inspect Routing completed'

c.run()
