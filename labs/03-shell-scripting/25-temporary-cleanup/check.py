import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Clean Up Temporary Files works as specified')
def _():
    r = subprocess.run(["bash", "-lc", "rm -f /tmp/lab-temp.* /home/user/output.txt; /home/user/temp-process.sh /home/user/input.txt /home/user/output.txt && grep -qx HELLO /home/user/output.txt && ! compgen -G '/tmp/lab-temp.*' >/dev/null; ! /home/user/temp-process.sh /home/user/missing /home/user/x 2>/dev/null; ! compgen -G '/tmp/lab-temp.*' >/dev/null"], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Clean Up Temporary Files works as specified'

c.run()
