# Use Command Substitution

## Scenario

A report needs the current hostname and UTC date.

## Tasks

1. Create `/home/user/build-info.sh`.
2. Print `host=<short-hostname>` and `date=<UTC YYYY-MM-DD>`.
3. Derive both values from commands at runtime.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
