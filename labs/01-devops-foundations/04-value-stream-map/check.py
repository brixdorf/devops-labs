import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Map a Delivery Value Stream completed')
def _():
    command = "test -f /home/user/value-stream.md && awk 'BEGIN{IGNORECASE=1} /Plan/{p=NR}/Code/{c=NR}/Build/{b=NR}/Test/{t=NR}/Release/{r=NR}/Deploy/{d=NR}/Operate/{o=NR}/Monitor/{m=NR} END{exit !(p<c&&c<b&&b<t&&t<r&&r<d&&d<o&&o<m)}' /home/user/value-stream.md && grep -Eiq '^Bottleneck:[[:space:]]*Test' /home/user/value-stream.md"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Map a Delivery Value Stream completed'

c.run()
