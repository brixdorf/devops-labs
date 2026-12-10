# Diagnose a Broken Web Service

## Scenario

linux

## Tasks

1. Inspect `/home/user/web.env` and `/home/user/client.env`.
2. Change the client endpoint to `http://127.0.0.1:18082`.
3. Verify the endpoint returns HTTP 200 and write `web-ok` to `/home/user/web-check.txt`.

## Expected outcome

All automated checks pass. Do not modify unrelated files.
