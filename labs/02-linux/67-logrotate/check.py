import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Configure Log Rotation completed')
def _():
    result = subprocess.run(["bash", "-lc", "f=/home/user/sandbox-root/etc/logrotate.d/demo; grep -qx '/var/log/demo.log {' $f && grep -Eq '^[[:space:]]*weekly$' $f && grep -Eq '^[[:space:]]*rotate 4$' $f && grep -Eq '^[[:space:]]*compress$' $f && grep -Eq '^[[:space:]]*missingok$' $f && grep -Eq '^[[:space:]]*notifempty$' $f"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Configure Log Rotation completed'

c.run()
