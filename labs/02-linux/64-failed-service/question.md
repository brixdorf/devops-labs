# Diagnose a Failed Service

## Scenario

linux

## Tasks

1. Inspect `/home/user/service-status.txt` and `/home/user/journal.log`.
2. Write `root-cause=permission-denied-config` to `/home/user/diagnosis.txt`.
3. Change `/home/user/demo/app.conf` to mode `640`.

## Expected outcome

All automated checks pass. Do not modify unrelated files.
