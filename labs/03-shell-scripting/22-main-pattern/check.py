import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Structure a Script with Main works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'grep -q \'main "\\$@"\' /home/user/greet.sh && test "$(/home/user/greet.sh Salah)" = \'hello Salah\'; /home/user/greet.sh >/dev/null 2>&1; test $? -eq 2'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Structure a Script with Main works as specified'

c.run()
