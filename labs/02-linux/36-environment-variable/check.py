import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Persist an Environment Variable passed')
def _():
    command = 'bash -c \'source /home/user/profile.d/app.sh; test "$APP_ENV" = staging\''
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Persist an Environment Variable passed'

c.run()
