import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Write an nftables Firewall Policy completed')
def _():
 r=subprocess.run(["bash","-lc","grep -q 'policy drop' /home/user/nftables.conf && grep -q 'established,related accept' /home/user/nftables.conf && grep -q 'tcp dport 443 accept' /home/user/nftables.conf"],text=True,capture_output=True)
 ensure(r.returncode==0,"Network result is incorrect. "+(r.stderr.strip() or r.stdout.strip() or "Inspect the requested output."))
 return 'Write an nftables Firewall Policy completed'
c.run()
