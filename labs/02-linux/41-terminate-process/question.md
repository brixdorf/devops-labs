# Terminate a Stale Process

## Scenario

You are preparing a Linux host during a controlled operations task. Terminate the process whose PID is stored in `/home/user/stale.pid`, leaving the PID file for audit.

## Tasks

1. Terminate the process whose PID is stored in `/home/user/stale.pid`, leaving the PID file for audit.
2. Verify the final state with an appropriate read-only command before submitting.

## Expected outcome

All checks pass. Use standard Linux tools and preserve any unrelated files.
