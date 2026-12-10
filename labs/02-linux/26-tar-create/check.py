import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create a Tar Archive passed')
def _():
    command = 'tar -tf /home/user/backup.tar | grep -qx project/settings.conf && tar -xOf /home/user/backup.tar project/settings.conf | grep -qx secure=true'
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Create a Tar Archive passed'

c.run()
