# Return Meaningful Exit Codes

## Scenario

Monitoring needs a script whose exit status reflects a file state.

## Tasks

1. Create `/home/user/check-file.sh`.
2. Exit 0 and print `OK` for a non-empty readable file.
3. Exit 1 and print `EMPTY`; exit 2 and print `MISSING`.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
