import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Test TCP Connectivity completed')
def _():
    result = subprocess.run(["bash", "-lc", "grep -qx reachable /home/user/tcp-status.txt && python3 - <<'PY2'\nimport socket\ns=socket.create_connection(('127.0.0.1',18080),2); s.close()\nPY2"], text=True, capture_output=True)
    ensure(result.returncode == 0, "Required state is incomplete. " + (result.stderr.strip() or result.stdout.strip() or "Inspect the task requirements."))
    return 'Test TCP Connectivity completed'

c.run()
