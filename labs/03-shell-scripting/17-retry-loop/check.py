import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Implement a Bounded Retry Loop works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'rm -f /tmp/retry-n; test "$(/home/user/retry.sh 3 bash -c \'n=$(cat /tmp/retry-n 2>/dev/null || echo 0); n=$((n+1)); echo $n >/tmp/retry-n; test $n -ge 2\')" = \'success attempt=2\'; /home/user/retry.sh 2 false >/tmp/r; test $? -eq 1 && grep -qx failed /tmp/r'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Implement a Bounded Retry Loop works as specified'

c.run()
