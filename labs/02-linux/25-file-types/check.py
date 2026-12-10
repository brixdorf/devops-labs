import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Identify File Types passed')
def _():
    command = "grep -q '/home/user/samples/text.txt:.*text' /home/user/file-types.txt && grep -q '/home/user/samples/run.sh:.*script' /home/user/file-types.txt && grep -q '/home/user/samples/archive.gz:.*gzip' /home/user/file-types.txt"
    result = subprocess.run(["bash", "-lc", command], text=True, capture_output=True)
    ensure(result.returncode == 0, "The required final state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the files and permissions named in the task."))
    return 'Identify File Types passed'

c.run()
