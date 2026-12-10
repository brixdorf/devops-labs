# Solution approach

1. Create `/home/user/validate-env.sh` accepting a file path.
2. Require non-empty APP_ENV, PORT, LOG_LEVEL assignments.
3. Print `configuration-valid`; missing keys exit 1.
