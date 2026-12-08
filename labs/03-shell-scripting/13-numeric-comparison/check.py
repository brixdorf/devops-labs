import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Compare Numeric Thresholds works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'test "$(/home/user/classify-usage.sh 79)" = OK && test "$(/home/user/classify-usage.sh 80)" = WARNING && test "$(/home/user/classify-usage.sh 95)" = CRITICAL; /home/user/classify-usage.sh abc >/dev/null 2>&1; test $? -eq 2'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Compare Numeric Thresholds works as specified'

c.run()
