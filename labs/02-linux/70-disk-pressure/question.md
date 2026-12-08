# Troubleshoot Disk Pressure

## Scenario

linux

## Tasks

1. Find the largest file under `/home/user/pressure`.
2. Delete only `.cache` files older than 7 days.
3. Write the remaining directory size with `du -sh` to `/home/user/pressure-after.txt`.

## Expected outcome

All automated checks pass. Do not modify unrelated files.
