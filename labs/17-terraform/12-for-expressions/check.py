import subprocess
from labcheck import Checker, ensure
c=Checker()
@c.test('Transform Data with For Expressions validates successfully')
def _():
 r=subprocess.run(["bash","-lc",'cd /home/user/terraform && terraform fmt -check -diff && terraform init -backend=false -input=false >/dev/null && terraform validate >/dev/null && grep -q \'required_version = ">= 1.6.0"\' main.tf && grep -q \'control = "for-expressions"\' main.tf && grep -q \'domain  = "expressions"\' main.tf && grep -q \'resource "terraform_data" "exercise"\' main.tf && grep -q \'output "exercise_control"\' main.tf'],text=True,capture_output=True)
 ensure(r.returncode==0,"Terraform configuration is incomplete. "+(r.stderr.strip() or r.stdout.strip() or "Run fmt, init, and validate."))
 return 'Transform Data with For Expressions validates successfully'
c.run()
