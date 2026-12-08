# Run a Deployment Preflight

## Scenario

Gate a deployment on files, environment, disk threshold, and port format.

## Tasks

1. Create `/home/user/preflight.sh` accepting config path, required free MB, and port.
2. Require readable config, APP_ENV, sufficient `/home/user` free space, and port 1–65535.
3. Print one PASS/FAIL line per check plus `READY` or `BLOCKED`; failure exits 1.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
