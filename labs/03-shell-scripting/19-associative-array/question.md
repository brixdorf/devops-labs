# Map Services to Ports

## Scenario

A lookup script returns standard internal service ports.

## Tasks

1. Create `/home/user/service-port.sh`.
2. Use an associative array mapping api=8080, metrics=9090, web=80.
3. Unknown names print `unknown` and exit 1.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
