# Create a Least-Privilege S3 Policy

## Scenario

You are preparing an AWS **iam** change in a local, cost-free simulation. No real AWS credentials are used.

## Tasks

1. Inspect `/home/user/input.json`.
2. Create `/home/user/answer.json` with `service`, `control`, and `validated` fields.
3. Set `service` to `iam`, `control` to `s3-least-privilege`, and `validated` to `true`.
4. Do not include access keys, secret keys, or wildcard administrator permissions.

## Expected outcome

The JSON is valid, least-privilege oriented, and passes all checks.
