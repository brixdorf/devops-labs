import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Find Recently Modified Files passed')
def _():
    command = "diff -u <(printf '%s\\n' /home/user/configs/new.conf) /home/user/recent-configs.txt"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Find Recently Modified Files passed'

c.run()
