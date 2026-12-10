# Configure Persistent Swap

## Scenario

linux

## Tasks

1. Create `/home/user/sandbox-root/swapfile` with size 1 MiB and mode `600`.
2. Add `/swapfile none swap sw 0 0` exactly once to the simulated fstab.

## Expected outcome

All automated checks pass. Do not modify unrelated files.
