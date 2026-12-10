import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create Reusable Logging Functions works as specified')
def _():
    r = subprocess.run(["bash", "-lc", "source /home/user/logging.sh; log_info 'service ready' >/tmp/i; log_error 'service failed' 2>/tmp/e; grep -Eq '^[0-9]{4}-[0-9]{2}-[0-9]{2}T.*Z INFO service ready$' /tmp/i && grep -Eq ' ERROR service failed$' /tmp/e"], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Create Reusable Logging Functions works as specified'

c.run()
