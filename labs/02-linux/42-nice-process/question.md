# Start a Low Priority Job

## Scenario

You are preparing a Linux host during a controlled operations task. Start `sleep 300` with nice value 10 and write its PID to `/home/user/low.pid`.

## Tasks

1. Start `sleep 300` with nice value 10 and write its PID to `/home/user/low.pid`.
2. Verify the final state with an appropriate read-only command before submitting.

## Expected outcome

All checks pass. Use standard Linux tools and preserve any unrelated files.
