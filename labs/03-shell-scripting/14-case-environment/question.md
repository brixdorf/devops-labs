# Select an Environment with Case

## Scenario

A release command maps environments to API endpoints.

## Tasks

1. Create `/home/user/environment.sh`.
2. Map dev, stage, prod to `https://dev.api`, `https://stage.api`, `https://api`.
3. Unknown environment prints `unsupported` and exits 2.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
