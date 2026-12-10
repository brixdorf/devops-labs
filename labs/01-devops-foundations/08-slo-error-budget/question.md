# Calculate an Error Budget

## Scenario

A customer-facing API needs a simple reliability target for a 30-day month.

## Tasks

1. Create `/home/user/slo.env`.
2. Set `SLO_PERCENT=99.9`, `WINDOW_DAYS=30`, and `ERROR_BUDGET_MINUTES=43.2`.
3. Add `POLICY=freeze-risky-releases-when-exhausted`.

## Expected outcome

All checks pass. Use standard Linux tools and preserve any unrelated files.
