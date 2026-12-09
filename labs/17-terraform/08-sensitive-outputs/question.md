# Protect Sensitive Outputs

## Scenario

A platform team needs a maintainable Terraform **outputs** implementation.

## Tasks

1. Create `/home/user/terraform/main.tf`.
2. Add a `terraform` block requiring Terraform `>= 1.6.0`.
3. Create a `terraform_data` resource named `exercise` whose input records `sensitive-outputs` and `outputs`.
4. Add output `exercise_control` returning the control name.
5. Run `terraform fmt`, `terraform init -backend=false`, and `terraform validate`.

## Expected outcome

The configuration is formatted, validates successfully, and records the requested Terraform control.
