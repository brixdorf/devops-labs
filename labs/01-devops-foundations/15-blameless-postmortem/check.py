import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Write a Blameless Postmortem completed')
def _():
    result = subprocess.run(["bash", "-lc", 'for h in Impact Timeline \'Root Cause\' \'Contributing Factors\' Resolution \'Action Items\'; do grep -qx "# $h" /home/user/postmortem.md || exit 1; done; test "$(grep -Ec \'^- \\[ \\] [a-z-]+: .+\' /home/user/postmortem.md)" -ge 2'], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Write a Blameless Postmortem completed'

c.run()
