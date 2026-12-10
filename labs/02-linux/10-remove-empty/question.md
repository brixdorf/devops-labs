# Remove Empty Staging Directories

## Scenario

You are preparing a Linux host during a controlled operations task. Remove `/home/user/staging/old/{a,b,c}` and then `old`, without deleting `/home/user/staging/keep`.

## Tasks

1. Remove `/home/user/staging/old/{a,b,c}` and then `old`, without deleting `/home/user/staging/keep`.
2. Verify the final state with an appropriate read-only command before submitting.

## Expected outcome

All checks pass. Use standard Linux tools and preserve any unrelated files.
