import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Validate String Inputs works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'test "$(/home/user/validate-name.sh api-v2)" = valid && ! /home/user/validate-name.sh API && ! /home/user/validate-name.sh \'\''], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Validate String Inputs works as specified'

c.run()
