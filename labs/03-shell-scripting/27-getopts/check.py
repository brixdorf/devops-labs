import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Parse Options Safely works as specified')
def _():
    r = subprocess.run(["bash", "-lc", "diff -u <(printf '%s\\n' source=/data destination=/backup verbose=true) <(/home/user/options.sh -v -s /data -d /backup); /home/user/options.sh -s /data >/dev/null 2>&1; test $? -eq 2"], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Parse Options Safely works as specified'

c.run()
