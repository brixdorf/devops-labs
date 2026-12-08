# Solution approach

1. Inspect the supplied state.
2. Create simulated `/home/user/nftables.conf` with input policy drop, established/related, loopback, and TCP 443 allowed.
3. Validate the output and exit status.
