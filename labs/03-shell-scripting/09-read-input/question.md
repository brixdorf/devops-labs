# Validate Interactive Input

## Scenario

An operator must confirm a risky action.

## Tasks

1. Create `/home/user/confirm.sh`.
2. Read one line from stdin with `read -r`.
3. Accept `yes` or `YES`, print `confirmed`, and exit 0; otherwise print `cancelled` and exit 1.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
