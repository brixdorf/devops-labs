# Solution approach

1. Create `/home/user/health-check.sh` accepting CSV `name,status`.
2. Print `<name> PASS` for 200 and `<name> FAIL` otherwise.
3. Print totals; return 1 when any service fails.
