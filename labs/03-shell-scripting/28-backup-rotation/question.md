# Rotate Timestamped Backups

## Scenario

Keep only the five newest compressed backups.

## Tasks

1. Create `/home/user/backup.sh` accepting source directory and backup directory.
2. Create a timestamped `.tar.gz`.
3. Afterward retain exactly the five newest `backup-*.tar.gz` files.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
