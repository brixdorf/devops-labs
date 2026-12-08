# Process Positional Arguments

## Scenario

A deployment wrapper must report its target and remaining packages.

## Tasks

1. Create `/home/user/deploy-args.sh`.
2. Require environment then one or more package names.
3. Print `environment=<env>` then each package as `package=<name>`; invalid usage exits 2.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
