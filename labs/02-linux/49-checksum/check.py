import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Create and Verify a Checksum passed')
def _():
    command = "cd /home/user && sha256sum -c image.sha256 >/dev/null && grep -Eq '^[0-9a-f]{64}  image.bin$' image.sha256"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Create and Verify a Checksum passed'

c.run()
