# Use Bash Strict Mode

## Scenario

A deployment script must fail on unset inputs and pipeline errors.

## Tasks

1. Create `/home/user/strict-report.sh`.
2. Start with `set -euo pipefail`.
3. Require `REPORT_SOURCE`; count matching `ERROR` lines and print `errors=N`.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
