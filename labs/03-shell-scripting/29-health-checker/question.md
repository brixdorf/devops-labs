# Check Multiple Service Endpoints

## Scenario

Summarize service health from a deterministic endpoint file.

## Tasks

1. Create `/home/user/health-check.sh` accepting CSV `name,status`.
2. Print `<name> PASS` for 200 and `<name> FAIL` otherwise.
3. Print totals; return 1 when any service fails.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
