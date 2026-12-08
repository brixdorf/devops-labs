# Validate an Environment File

## Scenario

A deployment requires APP_ENV, PORT, and LOG_LEVEL.

## Tasks

1. Create `/home/user/validate-env.sh` accepting a file path.
2. Require non-empty APP_ENV, PORT, LOG_LEVEL assignments.
3. Print `configuration-valid`; missing keys exit 1.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
