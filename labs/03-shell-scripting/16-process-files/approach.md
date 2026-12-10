# Solution approach

1. Create `/home/user/archive-logs.sh` accepting a directory.
2. Rename each top-level `.log` file by appending `.archived`.
3. Handle spaces safely and leave non-log files unchanged.
