import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create a Systemd Service Unit completed')
def _():
    result = subprocess.run(["bash", "-lc", "f=/home/user/sandbox-root/etc/systemd/system/demo.service; grep -qx '\\[Unit\\]' $f && grep -qx '\\[Service\\]' $f && grep -qx '\\[Install\\]' $f && grep -qx 'User=appsvc' $f && grep -qx 'ExecStart=/usr/local/bin/demo' $f && grep -qx 'Restart=on-failure' $f && grep -qx 'WantedBy=multi-user.target' $f"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Create a Systemd Service Unit completed'

c.run()
