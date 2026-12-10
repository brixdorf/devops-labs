import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Amend Content repository state is correct')
def _():
 r=subprocess.run(["bash","-lc",'cd /home/user/git-lab && git rev-parse --is-inside-work-tree | grep -qx true && test "$(git branch --show-current)" = "main" && git log --format=%s | grep -qx \'feat: complete amend-content\' && git log --format=%s | grep -qx \'docs: record competency\' && grep -qx \'undo\' competency.txt && grep -qx \'amend-content\' <(tail -n1 competency.txt) && test -z "$(git status --porcelain)"'],text=True,capture_output=True)
 ensure(r.returncode==0,"Git state is incomplete. "+(r.stderr.strip() or r.stdout.strip() or "Inspect branch, history, and working tree."))
 return 'Amend Content repository state is correct'
c.run()
