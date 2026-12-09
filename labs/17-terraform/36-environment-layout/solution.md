# Complete solution

```bash
cat > /home/user/terraform/main.tf <<'EOF'
terraform {
  required_version = ">= 1.6.0"
}

locals {
  control = "environment-layout"
  domain  = "environments"
}

resource "terraform_data" "exercise" {
  input = {
    control = local.control
    domain  = local.domain
  }
}

output "exercise_control" {
  value = terraform_data.exercise.output.control
}
EOF
cd /home/user/terraform
terraform fmt
terraform init -backend=false -input=false >/dev/null
terraform validate
```
