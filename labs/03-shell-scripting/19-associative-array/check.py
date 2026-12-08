import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Map Services to Ports works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'test "$(/home/user/service-port.sh api)" = 8080 && test "$(/home/user/service-port.sh metrics)" = 9090; /home/user/service-port.sh db >/tmp/a; test $? -eq 1 && grep -qx unknown /tmp/a'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Map Services to Ports works as specified'

c.run()
