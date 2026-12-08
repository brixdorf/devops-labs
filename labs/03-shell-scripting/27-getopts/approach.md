# Solution approach

1. Create `/home/user/options.sh` using `getopts`.
2. Require `-s SOURCE` and `-d DEST`; optional `-v`.
3. Print `source=...`, `destination=...`, `verbose=true|false`; bad usage exits 2.
