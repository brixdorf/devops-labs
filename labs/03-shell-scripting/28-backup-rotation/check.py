import subprocess
from labcheck import Checker, ensure

c = Checker()

@c.test('Rotate Timestamped Backups works as specified')
def _():
    r = subprocess.run(["bash", "-lc", '/home/user/backup.sh /home/user/source-data /home/user/backups && test "$(find /home/user/backups -name \'backup-*.tar.gz\' | wc -l)" -eq 5 && newest=$(find /home/user/backups -name \'backup-*.tar.gz\' -printf \'%T@ %p\\n\' | sort -nr | head -1 | cut -d\' \' -f2-); tar -tzf "$newest" | grep -q \'./app.txt\''], text=True, capture_output=True)
    ensure(r.returncode == 0, "Script behavior is incorrect. " + (r.stderr.strip() or r.stdout.strip() or "Review the requirements and exit codes."))
    return 'Rotate Timestamped Backups works as specified'

c.run()
