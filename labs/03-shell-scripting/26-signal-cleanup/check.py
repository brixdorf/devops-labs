import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Handle Signals Gracefully works as specified')
def _():
    r = subprocess.run(["bash", "-lc", '/home/user/worker.sh & p=$!; sleep 1; test -f /home/user/worker.state; kill -TERM $p; wait $p; test ! -e /home/user/worker.state && grep -qx shutdown /home/user/worker.log'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Handle Signals Gracefully works as specified'

c.run()
