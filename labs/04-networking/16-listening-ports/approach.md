# Solution approach

1. Inspect the supplied state.
2. Detect local listener 18160 through `/proc/net/tcp` and write the decimal port to `/home/user/listener.txt`.
3. Validate the output and exit status.
