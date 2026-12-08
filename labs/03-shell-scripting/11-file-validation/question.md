# Validate Files and Directories

## Scenario

A preflight check validates a config file and data directory.

## Tasks

1. Create `/home/user/validate-paths.sh`.
2. Accept config path and directory path.
3. Print `ready` only when config is readable regular file and directory is writable; otherwise exit 1.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
