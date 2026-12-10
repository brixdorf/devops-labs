import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Process Positional Arguments works as specified')
def _():
    r = subprocess.run(["bash", "-lc", "diff -u <(printf '%s\\n' environment=stage package=api package='web ui') <(/home/user/deploy-args.sh stage api 'web ui') && /home/user/deploy-args.sh stage >/dev/null 2>&1; test $? -eq 2"], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Process Positional Arguments works as specified'

c.run()
