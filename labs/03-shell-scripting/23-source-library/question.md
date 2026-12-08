# Source a Shared Library

## Scenario

Two scripts share a common normalization function.

## Tasks

1. Create `/home/user/lib/common.sh` defining `normalize`.
2. Create `/home/user/normalize-env.sh` that sources the library.
3. Input ` Production ` must output `production`.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
