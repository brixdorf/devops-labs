# Parse Options Safely

## Scenario

A backup command accepts source, destination, and verbose mode.

## Tasks

1. Create `/home/user/options.sh` using `getopts`.
2. Require `-s SOURCE` and `-d DEST`; optional `-v`.
3. Print `source=...`, `destination=...`, `verbose=true|false`; bad usage exits 2.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
