# Solution approach

1. Create `/home/user/temp-process.sh`.
2. Use `mktemp` and a trap on EXIT.
3. Write uppercase input to the requested output; missing input exits non-zero without leaked `/tmp/lab-temp.*`.
