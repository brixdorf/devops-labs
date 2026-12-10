import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Process Multiple Files Safely works as specified')
def _():
    r = subprocess.run(["bash", "-lc", "rm -f '/home/user/log batch/'*.archived; touch '/home/user/log batch/api one.log' '/home/user/log batch/db.log'; /home/user/archive-logs.sh '/home/user/log batch' && test -f '/home/user/log batch/api one.log.archived' && test -f '/home/user/log batch/db.log.archived' && test -f '/home/user/log batch/readme.txt'"], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Process Multiple Files Safely works as specified'

c.run()
