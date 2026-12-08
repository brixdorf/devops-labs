import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Fix Shell Script Modes passed')
def _():
    command = 'test "$(find /home/user/scripts -type f -name \'*.sh\' ! -perm 750 -print -quit)" = \'\' && test "$(stat -c %a /home/user/scripts/readme.txt)" = 644'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Fix Shell Script Modes passed'

c.run()
