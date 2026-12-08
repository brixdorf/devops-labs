import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Schedule a Systemd Timer completed')
def _():
    result = subprocess.run(["bash", "-lc", "s=/home/user/sandbox-root/etc/systemd/system/cleanup.service; t=/home/user/sandbox-root/etc/systemd/system/cleanup.timer; grep -qx 'ExecStart=/usr/local/bin/cleanup' $s && grep -qx 'OnCalendar=daily' $t && grep -qx 'Persistent=true' $t && grep -qx 'WantedBy=timers.target' $t"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Schedule a Systemd Timer completed'

c.run()
