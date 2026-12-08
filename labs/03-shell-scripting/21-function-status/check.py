import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Use Function Return Codes works as specified')
def _():
    r = subprocess.run(["bash", "-lc", 'source /home/user/service-functions.sh; service_exists api /home/user/services.txt && ! service_exists db /home/user/services.txt && test -z "$(service_exists api /home/user/services.txt)"'], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Use Function Return Codes works as specified'

c.run()
