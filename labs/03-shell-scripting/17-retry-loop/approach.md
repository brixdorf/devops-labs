# Solution approach

1. Create `/home/user/retry.sh` accepting attempts and a command.
2. Retry until success or attempts are exhausted.
3. Print `success attempt=N`; exhaustion exits 1 and prints `failed`.
