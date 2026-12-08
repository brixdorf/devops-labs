# Compare Numeric Thresholds

## Scenario

A disk policy classifies integer usage percentages.

## Tasks

1. Create `/home/user/classify-usage.sh`.
2. 0–79 prints `OK`, 80–89 prints `WARNING`, 90–100 prints `CRITICAL`.
3. Non-integers or out-of-range values exit 2.

## Expected outcome

Create the requested executable script in `/home/user`. All checks must pass.
