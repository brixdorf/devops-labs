import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Analyze a Traffic Capture completed')
def _():
    result = subprocess.run(["bash", "-lc", "grep -qx 2 /home/user/http-count.txt && diff -u <(printf '%s\\n' 10.0.0.5 10.0.0.6) /home/user/source-ips.txt"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Analyze a Traffic Capture completed'

c.run()
