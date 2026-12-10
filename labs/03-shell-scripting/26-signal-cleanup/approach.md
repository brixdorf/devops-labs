# Solution approach

1. Create `/home/user/worker.sh`.
2. Create `/home/user/worker.state` while running.
3. On TERM or INT, remove state, append `shutdown` to `/home/user/worker.log`, and exit 0.
