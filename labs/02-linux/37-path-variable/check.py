import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Extend PATH Safely passed')
def _():
    command = 'bash -c \'old=$PATH; source /home/user/profile.d/tools.sh; test "${PATH%%:*}" = /opt/tools/bin; test "${PATH#*:}" = "$old"\''
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Extend PATH Safely passed'

c.run()
