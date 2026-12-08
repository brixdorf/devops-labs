import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Configure a Local Firewall Rule completed')
def _():
    result = subprocess.run(["bash", "-lc", "f=/home/user/sandbox-root/etc/nftables.conf; grep -q 'policy drop' $f && grep -q 'ct state established,related accept' $f && grep -q 'iif lo accept' $f && grep -q 'tcp dport 8080 accept' $f"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Configure a Local Firewall Rule completed'

c.run()
