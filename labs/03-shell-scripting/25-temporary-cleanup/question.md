# Clean Up Temporary Files

## Scenario

A processor must not leave temporary files after success or failure.

## Tasks

1. Create `/home/user/temp-process.sh`.
2. Use `mktemp` and a trap on EXIT.
3. Write uppercase input to the requested output; missing input exits non-zero without leaked `/tmp/lab-temp.*`.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
