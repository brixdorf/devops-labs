import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Read a File Line by Line works as specified')
def _():
    r = subprocess.run(["bash", "-lc", "diff -u <(printf '%s\\n' 'item=api server' 'item=db\\primary' item=worker) <(/home/user/inventory.sh /home/user/items.txt)"], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Read a File Line by Line works as specified'

c.run()
