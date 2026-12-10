import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create a Compressed Archive passed')
def _():
    command = 'gzip -t /home/user/logs.tar.gz && tar -tzf /home/user/logs.tar.gz | grep -qx logset/app.log'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Create a Compressed Archive passed'

c.run()
