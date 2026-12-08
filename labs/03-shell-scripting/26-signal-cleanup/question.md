# Handle Signals Gracefully

## Scenario

A worker must record shutdown and clean its state file on TERM.

## Tasks

1. Create `/home/user/worker.sh`.
2. Create `/home/user/worker.state` while running.
3. On TERM or INT, remove state, append `shutdown` to `/home/user/worker.log`, and exit 0.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
